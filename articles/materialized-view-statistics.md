# materialized_view_statistics

> `INFORMATION_SCHEMA.JOBS`의 필드로, **쿼리가 구체화 뷰를 썼는지(chosen), 안 썼다면 왜인지(rejected_reason)** 알려 준다.

## 쉽게 말하면
영수증에 "쿠폰 사용됨 / 안 됨(사유)"이 적혀 있는 것과 같다.

## 자세히
(BigQuery 문서 직접 확인.)
- 확인 방법: 질의 계획의 `READ` 단계 `FROM`에 뷰 이름이 있는지, `INFORMATION_SCHEMA.JOBS`의 `materialized_view_statistics`, `total_bytes_billed`, `query_info.performance_insights`.
- 뷰 항목의 `chosen`이 `TRUE`이면 사용됨. 아니면 `rejected_reason`을 본다.
- 항목에 뷰가 없으면 뷰를 직접 질의하고, 쿼리의 투영·집계·필터를 뷰 정의와 비교한다.

## 그림으로 보기
```mermaid
flowchart LR
  J["JOBS 뷰"] --> S["materialized_view_statistics"]
  S --> C{"chosen?"}
  C -->|TRUE| U["사용됨"]
  C -->|FALSE| R["rejected_reason 확인"]
```

## 예시
```sql
SELECT job_id, materialized_view_statistics FROM `region-us`.INFORMATION_SCHEMA.JOBS WHERE ...
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| chosen | 사용 여부 |
| [rejected_reason](#mv-rejected-reason-cost) | 사용 안 한 이유 |

## 더 읽을거리
- [BigQuery: Use materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-use) — 직접 읽음.
