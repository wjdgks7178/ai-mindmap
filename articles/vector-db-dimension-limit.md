# 벡터 DB 차원 제한

> 벡터 저장소마다 **저장할 수 있는 최대 차원**과 **인덱스를 만들 수 있는 최대 차원**이 다르다. 임베딩 모델의 기본 차원이 이 한도를 넘으면 `dimensions`로 줄이거나, 반정밀도·이진 양자화·부분 벡터 같은 우회법을 써야 한다.

## 쉽게 말하면
책장이 있는데 칸 높이가 30cm다. 35cm 책은 책장에 놓을 수는 있어도(저장), 칸 정리 도구(인덱스)에는 못 끼운다. 방법은 책을 작게 접거나(차원 축소) 얇은 판형으로 다시 찍거나(반정밀도), 표지 일부만 따로 모아 찾아본 뒤 본문을 확인하는 것(재순위)이다.

## 자세히
출처: pgvector 저장소 README(직접 읽음), OpenAI 임베딩 가이드(직접 읽음). 다른 벡터 DB(Qdrant, Pinecone 등)의 한도는 이번에 확인하지 않았다.
- **OpenAI 모델 기본 차원**: `text-embedding-3-small` 1536, `text-embedding-3-large` 3072. 가이드는 `dimensions`로 줄이는 것을 권하고, 256차원으로 줄인 large가 MTEB에서 1536차원 ada-002보다 낫다고 서술한다. 가이드가 말하는 한도 시나리오는 "저장소가 1024차원까지만 지원하면 large에 `dimensions=1024`"뿐이며, 일반적 한도 표는 없다.
- **pgvector 한도(README)**
  | 타입 | 저장 한도 | HNSW 인덱스 | IVFFlat 인덱스 |
  |---|---|---|---|
  | vector | 16,000차원 | 2,000차원 | 2,000차원 |
  | halfvec(반정밀도) | 16,000차원 | 4,000차원 | 4,000차원 |
  | bit(이진) | 저장 `차원/8+8`바이트 | 64,000차원 | 64,000차원 |
  | sparsevec | 비영 원소 16,000개 | 비영 원소 1,000개 | 미표기 |
  → 3072차원 vector는 저장은 되지만 HNSW 인덱스가 불가하다(2,000 초과).
- **큰 벡터를 다루는 방법(README)**
  1. **`dimensions`로 줄여 생성**(1024 또는 1536 등).
  2. **halfvec**: 저장하거나 `halfvec` 캐스트 표현식 인덱스로 4,000차원까지.
  3. **이진 양자화**: `binary_quantize` 표현식을 `bit`로 인덱스(최대 64,000차원), 후보를 원본 벡터로 **재순위**해 재현율 보완.
  4. **부분 벡터**: 모델이 지원하면 앞부분만 `subvector`로 인덱스하고 전체 벡터로 재순위.
  5. 차원 축소(FAQ에도 대안으로 소개).
- **수동 자르기 주의**: OpenAI 가이드는 직접 잘랐다면 **L2 노름으로 다시 정규화**해야 한다고 한다(예: 앞 256개 값 유지 후 노름으로 나눔).
- **선택 기준(제안)**: ① 인덱스 한도 ② 저장·메모리 비용(차원에 비례) ③ 내 데이터 평가 점수([도메인별 임베딩 평가](#domain-specific-embedding-eval)). 차원을 바꾸면 이미 저장한 벡터도 다시 생성해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  M["임베딩 차원 3072"] --> Q{"저장소 인덱스 한도 이내?"}
  Q -->|"예"| OK["그대로 사용"]
  Q -->|"아니오"| A["dimensions로 줄여 생성"]
  Q -->|"아니오"| B["halfvec 또는 이진 양자화 + 재순위"]
  A --> N["수동 자르기는 L2 정규화"]
```
```mermaid
flowchart LR
  T["vector 3072"] --> S["저장 가능(≤16,000)"]
  T --> X["HNSW 불가(>2,000)"]
  H["halfvec 캐스트 인덱스"] --> OK2["4,000까지 가능"]
```

## 예시
```python
# OpenAI: 1024차원으로 생성
client.embeddings.create(model="text-embedding-3-large",
                         input="text", dimensions=1024)
```
```sql
-- pgvector: halfvec 캐스트 표현식 인덱스(3072차원 vector 컬럼)
CREATE INDEX ON items USING hnsw ((embedding::halfvec(3072)) halfvec_cosine_ops);
```
- 교육 활용: 모델 3종의 차원과 DB 한도를 표로 놓고 "저장만 되는지, 인덱스도 되는지"를 판정하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 저장 한도 | 컬럼에 넣을 수 있는 최대 차원 |
| 인덱스 한도 | 근사 검색 인덱스가 지원하는 최대 차원(저장 한도보다 작을 수 있음) |
| [dimensions 파라미터](#embedding-dimensions-parameter) | 모델이 처음부터 짧은 벡터를 만들게 하는 방법 |
| 이진 양자화 | 값 하나를 1비트로 줄여 메모리 절감, 재순위 필요 |

## 더 읽을거리
- [pgvector README](https://github.com/pgvector/pgvector) — 타입별 한도와 큰 벡터 우회법(직접 읽음).
- [OpenAI Embeddings guide](https://developers.openai.com/api/docs/guides/embeddings) — dimensions와 정규화(직접 읽음).
