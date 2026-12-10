# hnsw.ef_search

> HNSW 질의 시 **탐색 후보 수**를 정하는 설정. 기본 **40**이며 올리면 재현율이 좋아지고 질의가 느려진다.

## 쉽게 말하면
길을 찾을 때 샛길을 몇 개까지 더 살펴볼지 정하는 폭이다. 넓게 볼수록 정확하지만 오래 걸린다.

## 자세히
(pgvector README 직접 확인.)
```sql
SET hnsw.ef_search = 100;
```
- 기본 `hnsw.ef_search = 40`. 값이 클수록 재현율↑·질의 속도↓.
- 빌드 시 파라미터: `m = 16`, `ef_construction = 64`(기본). `ef_construction`을 올리면 재현율은 좋아지나 빌드가 느려진다.
- HNSW는 IVFFlat보다 **속도-재현율 균형이 낫지만** 빌드가 느리고 메모리를 더 쓴다.
- 차원 제한: `vector` 2,000, `halfvec` 4,000, `bit` 64,000, `sparsevec` 비영 요소 1,000까지(HNSW 인덱싱 기준).

## 그림으로 보기
```mermaid
flowchart LR
  E["ef_search ↑"] --> R["재현율 ↑"]
  E --> L["지연 ↑"]
```

## 예시
검증 질의 세트로 ef_search를 40/100/200으로 바꿔 재현율과 지연을 측정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ef_construction | 빌드 시 품질 |
| ef_search | 질의 시 탐색 폭 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
