# refresh_interval_minutes

> BigQuery 구체화 뷰의 **자동 새로 고침 주기(분)** 를 정하는 옵션.

## 쉽게 말하면
신문 가판대에서 "몇 분마다 새 신문으로 교체할지" 정하는 주기다.

## 자세히
(BigQuery 문서 직접 확인.)
- 문서의 예시는 `refresh_interval_minutes = 60`, ALTER 예시는 `120`. 문서 페이지는 기본값과 허용 범위를 직접 적지 않고 별도 관리 페이지를 가리킨다(이 글에서 그 페이지는 읽지 못했다).
- 자동 새로 고침을 끄지 않으면 BigQuery가 비동기로 새로 고침을 시작하고, 정책이 없으면 수동으로 새로 고쳐야 한다.
- `enable_refresh = true` 예시가 쓰인다(생략 시 동작은 문서에 없음).
- `max_staleness`와 함께 쓸 때는 **새로 고침이 최신성 허용 구간 안에 끝나도록** 설계해야 기본 테이블을 읽지 않는다.
```sql
CREATE MATERIALIZED VIEW mv OPTIONS (enable_refresh = true, refresh_interval_minutes = 60) AS SELECT ...
```

## 그림으로 보기
```mermaid
flowchart LR
  B["기본 테이블 변경"] --> R["자동 새로 고침 (주기마다)"]
  R --> M["구체화 뷰 갱신"]
```

## 예시
매 60분마다 일별 매출 집계 뷰를 갱신.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| refresh_interval_minutes | 갱신 주기 |
| [max_staleness](#max-staleness) | 허용하는 데이터 낡음 정도 |

## 더 읽을거리
- [BigQuery: Create materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-create) — 직접 읽음.
