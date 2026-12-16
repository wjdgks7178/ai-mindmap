# pgvector 연산자 목록

> PostgreSQL 확장 pgvector가 벡터 사이 거리를 SQL에서 계산하는 **연산자 모음**: `<->`(L2), `<#>`(내적 음수), `<=>`(코사인), `<+>`(L1) 등.

## 쉽게 말하면
두 지점 사이를 재는 자가 여러 종류 있다. 직선거리(L2), 바둑판 길 따라가는 거리(L1), 방향이 얼마나 다른지(코사인). 각 자에 이름 대신 기호가 붙어 있어 `ORDER BY embedding <=> 질의벡터`처럼 쓴다.

## 자세히
(pgvector README, 2026-12-16 확인.)
| 연산자 | 의미 | 인덱스 연산자 클래스 |
|---|---|---|
| `<->` | L2(유클리드) 거리 | `vector_l2_ops` |
| `<#>` | **음수** 내적(실제 값은 −1을 곱함) | `vector_ip_ops` |
| `<=>` | 코사인 거리 | `vector_cosine_ops` |
| `<+>` | L1(택시캡) 거리 | `vector_l1_ops` (README상 HNSW) |
| `<~>` | 해밍 거리(비트 벡터) | `bit_hamming_ops` |
| `<%>` | 자카드 거리(비트 벡터) | `bit_jaccard_ops` (HNSW) |
- 내적이 음수로 나오는 이유: PostgreSQL 인덱스는 **오름차순 정렬**로 가까운 것을 찾으므로 값이 클수록 비슷한 내적을 부호 반전해 "작을수록 가깝게" 맞춘다.
- `halfvec`, `sparsevec`는 접두사를 바꾼다(예: `halfvec_l2_ops`).
- 인덱스를 타려면 쿼리에 `ORDER BY <거리연산자> ... LIMIT n`이 있어야 하고, 인덱스의 연산자 클래스가 쿼리 연산자와 [일치](#operator-class-matching)해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질의 벡터"] --> O{"연산자 선택"}
  O -->|"<->"| L2["L2 직선거리"]
  O -->|"<=>"| C["코사인 방향 차이"]
  O -->|"<#>"| IP["음수 내적"]
  O -->|"<+>"| L1["L1 바둑판 거리"]
```

## 예시
```sql
CREATE INDEX ON items USING hnsw (embedding vector_cosine_ops);
SELECT id FROM items ORDER BY embedding <=> '[0.1,0.2,0.3]' LIMIT 5;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 코사인 거리 | 방향 비교(길이 무시) |
| 내적 | 길이도 반영, 정규화 벡터면 코사인과 순위 동일 |
| L2 | 절대 위치 차이 |

## 더 읽을거리
- [pgvector README](https://github.com/pgvector/pgvector) — 연산자·인덱스·튜닝.
