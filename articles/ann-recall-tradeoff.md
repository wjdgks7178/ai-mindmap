# 근사 검색의 재현율 트레이드오프

> 근사 최근접 이웃(ANN) 검색은 **속도를 얻는 대신 진짜 가까운 이웃 일부를 놓칠 수 있다.** 놓치지 않은 비율이 *재현율(recall)*이고, 검색 설정(probes·ef_search 등)으로 속도와 재현율을 맞바꾼다.

## 쉽게 말하면
시험지 채점을 빨리 끝내려고 "각 반에서 앞줄 몇 명만" 채점하면 빠르지만 만점자를 놓칠 수 있다. 더 많은 줄을 볼수록 정확하지만 느리다. 얼마나 놓쳐도 되는지를 정해 두고 그 한도에서 가장 빠른 설정을 고르는 것이 튜닝이다.

## 자세히
(출처: ANN-Benchmarks 페이지와 pgvector README를 열어 확인, 2026-12-05.)
- **재현율**: 진짜 k개 최근접 이웃 중 검색이 찾아낸 비율(질의 평균). ANN-Benchmarks는 **재현율 대 초당 질의 수(QPS)** 곡선으로 알고리즘을 비교하며, 나열된 데이터셋은 모두 k=10이다. 오른쪽 위에 있을수록 좋다.
- **조절 손잡이(pgvector)**: HNSW는 `hnsw.ef_search`(기본 40), IVFFlat은 `ivfflat.probes`(기본 1). 올리면 재현율↑·속도↓. `SET LOCAL`로 쿼리 한 건에만 적용할 수 있다.
- **재현율 직접 재기**: 트랜잭션 안에서 `SET LOCAL enable_indexscan = off`로 정확 검색을 돌려 근사 결과와 비교한다. 성능 문제는 `EXPLAIN (ANALYZE, BUFFERS)`로 본다.
- **필터의 함정**: 필터는 인덱스 스캔 **뒤에** 적용된다. 그래서 `LIMIT`보다 적은 행이 돌아올 수 있다. 문서 예시: HNSW 기본 `ef_search`=40에서 행의 10%만 조건에 맞으면 평균 약 4건. 해결책은 **반복 인덱스 스캔(iterative scan)**: `hnsw.iterative_scan`(`strict_order`/`relaxed_order`), `ivfflat.iterative_scan`(`relaxed_order`). 상한은 `hnsw.max_scan_tuples`(기본 20,000) 등. relaxed는 순서가 약간 어긋나는 대신 재현율이 높다.
- **RAG에서의 의미(일반 지식)**: 재현율이 낮으면 근거 문서를 놓쳐 답이 틀려질 수 있다. 목표 재현율(예: 95% 이상)을 정하고 지연 시간과 함께 측정한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["탐색 범위 확대<br/>probes·ef_search ↑"] --> R["재현율 ↑"]
  S --> L["지연 시간 ↑"]
```
```mermaid
flowchart TD
  Q["필터 있는 ANN 질의"] --> I["인덱스 스캔: 후보 ef_search개"]
  I --> F["필터 적용"]
  F --> N["남는 행이 LIMIT보다 적을 수 있음"]
  N --> IT["해결: iterative scan"]
```

## 예시
```sql
-- 한 쿼리에서만 재현율을 높임
BEGIN;
SET LOCAL hnsw.ef_search = 100;
SELECT id FROM docs WHERE tenant_id = 7 ORDER BY embedding <=> '[...]' LIMIT 10;
COMMIT;
-- 재현율 측정: 정확 검색 결과와 비교
BEGIN; SET LOCAL enable_indexscan = off;
SELECT id FROM docs ORDER BY embedding <=> '[...]' LIMIT 10; COMMIT;
```

## 헷갈리는 것과 비교
| 개념 | 의미 |
|---|---|
| 재현율(recall) | 진짜 이웃 중 찾은 비율 |
| 정밀도(precision) | 돌려준 것 중 맞는 비율(여기선 k가 같아 보통 같은 값) |
| QPS·지연 시간 | 속도 쪽 지표 |
| [IVFFlat](#ivfflat-index) | probes로 조절 |
| [HNSW](#hnsw-index) | ef_search로 조절 |

## 더 읽을거리
- [ANN-Benchmarks](https://ann-benchmarks.com/) — 재현율-QPS 비교 기준, 데이터셋 목록(열어 확인).
- [pgvector README](https://github.com/pgvector/pgvector) — ef_search, 반복 스캔, 정확 검색 비교(열어 확인).
