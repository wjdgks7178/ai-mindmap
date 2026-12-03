# named vectors 마이그레이션

> 한 컬렉션(문서 저장 공간) 안에 **이름이 붙은 여러 벡터 공간**을 둘 수 있게 하는 기능으로, 임베딩 모델을 바꿀 때 컬렉션을 새로 만들지 않고 **새 벡터 이름을 추가해 점진적으로 전환**한다.

## 쉽게 말하면
서랍장 한 칸에 "한국어 색인 카드"와 "영어 색인 카드" 두 줄을 같이 꽂아 두는 것이다. 새 색인 방식을 도입할 때 서랍장을 통째로 바꾸지 않고, 새 카드 줄을 하나 더 꽂아 채운 뒤 검색 때 어느 줄을 볼지 이름으로 고른다.

## 자세히
- **Qdrant(공식 벡터 문서 직접 읽음)**: 컬렉션 생성 때 이름별로 설정을 준다(예: `image` 크기 4·Dot, `text` 크기 5·Cosine, 희소 벡터도 가능, 이름은 고유). 각 점(point)의 `vector` 필드가 이름→값으로 매핑되고, **한 점이 모든 이름의 벡터를 다 가질 필요는 없다**. 검색은 질의 API에서 `using`에 이름을 지정한다. **v1.18.0부터 기존 컬렉션에 이름 있는 벡터를 추가·제거**할 수 있다(문서 문구: 컬렉션을 다시 만들지 않고). `PUT /collections/{collection_name}/vectors/{vector_name}`에 크기와 거리 지표를 준다.
- **Weaviate(공식 컬렉션 설정 문서 직접 읽음)**: `vectorConfig`로 이름별 `vectorizer`·`vectorIndexType`·`vectorIndexConfig`를 정한다. 예시는 HNSW·코사인의 `default`와 `body` 속성에 flat 인덱스를 쓴 `body_vectors`. 컬렉션 생성 **뒤에도 이름 있는 벡터를 추가**할 수 있다(절차는 별도 가이드). 제약: **기존 이름 벡터의 벡터라이저·인덱스 유형은 바꿀 수 없어서** 바꾸려면 **새 컬렉션을 만들어 이전**해야 한다. 이름 있는 벡터 삭제는 v1.40 이상. 단일 벡터 컬렉션도 나중에 이름 있는 벡터를 얻을 수 있으나 `default`라는 이름은 쓸 수 없다. 검색은 대상 벡터를 지정해야 한다.
- **점진 전환 절차(일반 원칙)**: ① 새 임베딩 모델용 이름(예: `emb_v2`)을 추가 ② 기존 문서를 새 모델로 임베딩해 채움(백필) ③ 신규 문서는 두 이름 모두에 저장 ④ [골든 쿼리](#golden-query-regression)로 `emb_v1`과 `emb_v2` 검색 품질 비교 ⑤ 서비스 검색을 `emb_v2`로 전환 ⑥ 안정되면 `emb_v1` 제거(Weaviate는 v1.40 이상). 같은 점에 두 벡터가 공존하므로 **문서 본문·메타데이터는 한 벌**만 유지된다.
- **언제 이 방법이 안 맞나**: 데이터베이스가 이름 있는 벡터를 지원하지 않을 때, 인덱스 유형·거리 방식을 바꾸고 싶은데 기존 이름 벡터는 변경 불가일 때(Weaviate), 저장 용량이 두 배 가까이 늘어나는 것이 부담일 때. 이런 경우에는 새 컬렉션과 [별칭 원자 교체](#index-alias-swap)가 낫다.
- **비용**: 벡터 두 벌의 저장·메모리·색인 비용이 전환 기간 동안 든다.

## 그림으로 보기
```mermaid
flowchart LR
  P["문서 점 하나"] --> V1["emb_v1 (옛 모델)"]
  P --> V2["emb_v2 (새 모델)"]
  Q["검색 질의"] -->|"using emb_v1"| V1
  Q -->|"using emb_v2"| V2
```
```mermaid
flowchart TD
  A["emb_v2 이름 추가"] --> B["기존 문서 백필"]
  B --> C["신규 문서는 두 이름에 저장"]
  C --> D["골든 쿼리로 품질 비교"]
  D --> E["검색을 emb_v2로 전환"]
  E --> F["emb_v1 제거"]
```

## 예시
```http
PUT /collections/docs/vectors/emb_v2
{ "size": 1024, "distance": "Cosine" }
```
```python
client.query_points("docs", query=vec_v2, using="emb_v2", limit=5)
```
- 업무 장면: 사내 문서 검색의 임베딩을 새 모델로 바꾸되 컬렉션과 메타데이터는 그대로 두고, 팀별로 순차 전환한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| named vectors 마이그레이션 | 같은 컬렉션에 새 벡터 이름을 추가 |
| [별칭 원자 교체](#index-alias-swap) | 새 컬렉션을 만들어 가리키는 곳을 바꿈 |
| [이중 쓰기](#dual-write-pattern) | 두 저장소에 동시에 씀 |
| 멀티벡터(late interaction) | 한 문서에 토큰별 여러 벡터를 두는 다른 개념 |

## 더 읽을거리
- [Vectors (Qdrant 문서)](https://qdrant.tech/documentation/concepts/vectors/) — 이름 있는 벡터, 추가·제거(v1.18.0)(직접 읽음).
- [Collection configuration (Weaviate 문서)](https://docs.weaviate.io/weaviate/config-refs/collections) — vectorConfig와 제약(직접 읽음).
