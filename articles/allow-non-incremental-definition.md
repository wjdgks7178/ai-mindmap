# allow_non_incremental_definition

> `OUTER JOIN`·`UNION`·`HAVING` 같은 기능이 있는 **비증분 구체화 뷰**를 만들게 해 주는 BigQuery 옵션.

## 쉽게 말하면
평소엔 새 장부 줄만 더하는 증분 계산을 하지만, 이 옵션은 "복잡한 계산은 장부 전체를 다시 계산해도 좋다"고 허락하는 것이다.

## 자세히
(BigQuery 문서 직접 확인.)
- 이 옵션은 반드시 `max_staleness`와 함께 쓴다. 만든 뒤에는 **변경할 수 없다**.
- 비증분 뷰는 **전체를 다시 계산**해야 새로 고쳐진다.
- 스마트 튜닝(자동 쿼리 재작성)이 적용되지 않으므로 직접 질의할 때만 쓸모 있다.
```sql
CREATE MATERIALIZED VIEW mv OPTIONS (allow_non_incremental_definition = true, max_staleness = INTERVAL "4:0:0" HOUR TO SECOND) AS ...
```

## 그림으로 보기
```mermaid
flowchart LR
  A["증분 뷰: 변경분만 반영"] --> L["제약: 지원 SQL 한정"]
  B["비증분 뷰: 전체 재계산"] --> M["OUTER JOIN·UNION·HAVING 허용"]
```

## 예시
LEFT OUTER JOIN이 필요한 일일 리포트 뷰를 4시간 허용 낡음으로 구성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 증분 | 빠른 갱신, SQL 제한 |
| 비증분 | SQL 자유, 전체 갱신, 튜닝 비적용 |

## 더 읽을거리
- [BigQuery: Create materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-create) — 직접 읽음.
