# 페이로드 인덱스

> 벡터에 붙은 메타데이터(페이로드) 중 **필터에 쓰는 필드를 미리 색인**해, 조건에 맞는 점을 빨리 찾고 쿼리 플래너가 일치 개수를 추정할 수 있게 하는 장치(Qdrant 용어).

## 쉽게 말하면
책 뒤의 "찾아보기"와 같다. 색인이 없으면 "신발"이 나오는 쪽을 찾으려 책 전체를 넘겨야 하지만, 색인이 있으면 바로 해당 쪽으로 간다.

## 자세히
Qdrant 인덱싱 문서와 필터링 가이드를 직접 읽었다.
- **필드 유형별 지원 조건**: keyword(정확 일치·부분 문자열, 선택적 접두 일치), integer(일치·범위, `lookup`·`range` 옵션), float(범위), bool(일치), geo(바운딩 박스·반경·다각형), datetime(범위), text(전문 검색, 토크나이저·대소문자·어간 옵션), uuid(일치, UUID 최적화).
- **쿼리 플래너에 정보 제공**: 인덱스가 필터에 맞는 점 개수를 추정해 검색 전략을 고르게 한다([필터 카디널리티와 쿼리 플래너](#filter-cardinality-planner)).
- **필터 가능한 HNSW와의 순서**: 필터 인지 간선은 페이로드 인덱스가 **먼저** 있을 때 HNSW가 만들어져야 생긴다. 데이터를 넣은 뒤 인덱스를 만들면 HNSW 재빌드가 필요하다. 그래서 가이드는 필터에 쓰는 필드의 인덱스를 **데이터 적재 전에** 만들라고 한다([필터 가능한 HNSW](#filterable-hnsw)).
- **메모리·디스크**: 페이로드 인덱스는 항상 디스크에 저장되고 기본적으로 `pinned` 메모리 단계에 올라간다. 크거나 드물게 쓰이는 인덱스는 `cached`·`cold`로 옮겨 메모리를 아끼되 지연이 늘 수 있다. 인덱스는 메모리·디스크를 쓰므로 필터에 쓰는 필드만, 결과를 가장 줄이는 필드부터 만든다. 값 종류가 많은 필드가 대체로 효율적이다. integer의 `lookup`·`range`를 끄면 메모리가 줄지만 끈 기능을 쓰는 필터는 크게 느려질 수 있다. strict mode는 인덱스 없는 필드 필터 쿼리를 거부할 수 있다.
- **주의(가이드)**: 부동소수는 `match` 대신 `range`, 객체 배열은 `nested` 조건, 정렬 스크롤은 범위 가능한 인덱스를 먼저 만든다. 희소 검색에만 쓰는 필드는 `enable_hnsw: false`로 추가 간선을 생략할 수 있다(v1.17+).
- **테넌트 인덱스**: keyword·uuid 필드에 `is_tenant`를 켜면 테넌트 데이터를 디스크에 모아 배치해 읽기를 줄인다([멀티테넌시](#multitenancy-single-collection)).

## 그림으로 보기
```mermaid
flowchart LR
  F["필터: brand=A AND price<100"] --> I["페이로드 인덱스<br/>keyword·float"]
  I --> C["일치 점 수 추정"]
  C --> P["쿼리 플래너"]
  P --> S["검색 전략 선택"]
```

```mermaid
flowchart TB
  O["권장 순서"] --> A["1. 페이로드 인덱스 생성"]
  A --> B["2. 데이터 적재"]
  B --> C["3. HNSW에 필터 인지 간선 생성"]
```

## 예시
```python
client.create_payload_index(
    collection_name="products",
    field_name="brand",
    field_schema="keyword",
)
```
(함수 이름·옵션은 문서의 개념에 맞춘 예시이며 정확한 서명은 사용 중인 클라이언트 문서를 확인한다. 실제 실행은 하지 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 벡터 인덱스(HNSW) | 의미 유사 이웃 찾기 |
| 페이로드 인덱스 | 메타데이터 조건 빠르게 찾기 |
| [사전/사후 필터](#pre-vs-post-filter) | 필터를 검색의 앞/뒤에 거는 방식. 인덱스가 이를 보조 |
| [필터 가능한 HNSW](#filterable-hnsw) | 이 인덱스가 있어야 생기는 추가 간선 |

## 더 읽을거리
- [Qdrant Indexing](https://qdrant.tech/documentation/concepts/indexing/) — 직접 읽음(앞 10만 자).
- [Filtering in Vector Search (Qdrant)](https://qdrant.tech/articles/vector-search-filtering/) — 직접 읽음.
