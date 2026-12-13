# 효과 없는 조건 제거

> 쿼리에 이미 더 좁은 조건이 있는데 넓은 조건이 또 붙어 있으면, 넓은 쪽은 **결과를 바꾸지 못하는 중복 조건**이다. `EXPLAIN`으로 실제 적용되는 필터를 보면 이런 조건을 찾아 지울 수 있고, 엔진에 따라 옵티마이저가 알아서 정리해 주기도 한다.

## 쉽게 말하면
"서울에 사는 사람 중 대한민국에 사는 사람"이라고 조건을 쓰면 뒤 조건은 있으나 마나다. 사람이 읽을 때 헷갈리기만 한다. 쿼리도 같은 이유로 중복 조건을 걷어 내면 읽기 쉽고 실수가 줄어든다.

## 자세히
(AWS Athena 문서의 EXPLAIN 예시는 이 지도의 [EXPLAIN으로 스캔 파일 확인](#explain-analyze-scan-files) 글이 정리한 내용을 따랐다. DuckDB 동작은 이 루틴이 DuckDB로 직접 실행해 확인했다.)
- **Athena 문서의 예(해당 글 요약)**: EXPLAIN으로 `filterPredicate`를 보면 옵티마이저가 조건을 합치거나 순서를 바꾼 결과가 보인다. 이미 `= 1500`이 있는데 `BETWEEN 1000 AND 2000`도 있으면 뒤 조건은 효과가 없어 지울 수 있다.
- **직접 실행(DuckDB, 200만 행 Parquet, `ts` 정렬 열)**: `EXPLAIN`이 보여 준 스캔 필터는 다음과 같았다.

| 쿼리 조건 | EXPLAIN의 스캔 필터 |
|---|---|
| `ts = 1500 AND ts BETWEEN 1000 AND 2000` | `ts = 1500` (뒤 조건 제거됨) |
| `ts = 1500` | `ts = 1500` |
| `ts BETWEEN 1000 AND 2000 AND ts >= 1000` | `(ts >= 1000) AND (ts <= 2000)` (중복 `>=` 제거됨) |
| `ts + 0 BETWEEN 1000 AND 2000` | `(ts >= 1000) AND (ts <= 2000)` (`+0` 정리됨) |
| `abs(ts - 1500) <= 500` | `abs((ts - 1500)) <= 500` (함수 식 그대로) |

  DuckDB는 중복·항등 조건을 스스로 단순화했지만 **함수로 감싼 조건은 범위 조건으로 바꾸지 않았다.** 이 규모에서는 모두 약 3ms로 시간 차이는 없었다(작은 데이터라 효과 판단은 어렵다).
- **엔진마다 다르다**: 어떤 엔진은 정리하고 어떤 엔진은 그대로 실행한다. Athena·Trino 계열은 EXPLAIN의 계획 조각에서, DuckDB는 `EXPLAIN`의 Filters 줄에서, Spark는 `explain()`의 `PushedFilters`에서 확인한다(일반 원칙, Spark·Trino는 이 글에서 직접 실행하지 않음).
- **제거해야 하는 이유(일반 원칙)**: ① 의도와 다르게 읽히는 위험 ② 나중에 한쪽만 고치다 모순이 생기는 위험(예: `= 1500`과 `BETWEEN 2000 AND 3000`이면 결과가 비어 버림) ③ 옵티마이저가 못 정리하는 엔진에서 불필요한 계산.
- **함수로 감싼 조건은 고치기**: `abs(ts-1500)<=500`은 `ts BETWEEN 1000 AND 2000`으로 바꿔 쓰면 통계 기반 스킵이 쉬워진다(일반 원칙, 이 글에서 성능은 측정하지 않음).

## 그림으로 보기
```mermaid
flowchart TD
  Q["WHERE ts = 1500 AND ts BETWEEN 1000 AND 2000"] --> O["옵티마이저/EXPLAIN 확인"]
  O --> F["실제 필터: ts = 1500"]
  F --> R["뒤 조건은 효과 없음 → 쿼리에서 삭제"]
```
```mermaid
flowchart LR
  A["함수로 감싼 조건"] --> B["범위 조건으로 다시 쓰기"]
  B --> C["스킵·프루닝에 유리"]
```

## 예시
```sql
EXPLAIN SELECT count(*) FROM read_parquet('sorted.pq')
WHERE ts = 1500 AND ts BETWEEN 1000 AND 2000;
-- Filters: ts = 1500
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 효과 없는 조건 | 다른 조건 때문에 결과가 안 바뀌는 중복 조건 |
| [파티션 프루닝](#data-partitioning-pruning) | 조건으로 파티션을 통째로 제외 |
| [EXPLAIN 스캔 확인](#explain-analyze-scan-files) | 이 점검을 하는 도구 |
| 모순 조건 | 동시에 참일 수 없어 결과가 항상 비는 조건 |

## 더 읽을거리
- [DuckDB 문서 — EXPLAIN](https://duckdb.org/docs/2.0/guides/meta/explain.html) — EXPLAIN은 질의를 실행하지 않고 물리 계획과 추정 행 수를 보여 준다(직접 읽음)
