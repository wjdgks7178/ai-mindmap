# 구체화 뷰 SQL 제약

> BigQuery의 **증분(incremental) 구체화 뷰**는 아무 SQL이나 허용하지 않는다. 변경분만 더해 갱신할 수 있는 형태(집계 함수·조건·단순 조인)만 되고, 윈도 함수·RIGHT/FULL 조인·비결정 함수 등은 막힌다.

## 쉽게 말하면
가계부의 "월 합계" 칸은 새 영수증이 들어올 때마다 숫자만 더하면 되니 자동 갱신이 쉽다. 하지만 "상위 10% 평균" 같은 칸은 영수증 하나가 바뀌면 전부 다시 계산해야 한다. 구체화 뷰도 "더하기식으로 고칠 수 있는 계산"만 증분 갱신을 허락한다.

## 자세히
(BigQuery 문서 "Create materialized views"의 지원 SQL 절을 직접 읽었다. Preview 기능은 바뀔 수 있으니 문서를 확인한다.)
- **허용 패턴**: 선택적 `WITH`/CTE, `SELECT [ALL|DISTINCT]`, `FROM`(테이블·조인·필드 경로·`UNNEST`·CTE), 선택적 `WHERE`·`GROUP BY`.
- **집계 규칙**: 집계는 **출력 열이어야** 한다. 집계 값을 계산·필터·조인에 다시 쓸 수 없다(예: `COUNT(*) / 10`).
- **허용 집계 함수**: `ANY_VALUE`, `APPROX_COUNT_DISTINCT`, `ARRAY_AGG`, `AVG`, `BIT_AND/OR/XOR`, `COUNT`, `COUNTIF`, `HLL_COUNT.INIT`, `LOGICAL_AND/OR`, `MAX`, `MIN`, `MAX_BY`, `MIN_BY`, `SUM`. 일부는 `STRUCT`·`ARRAY` 대상이면 안 된다.
- **조인**: `RIGHT`/`FULL OUTER JOIN`과 셀프 조인은 불가. `LEFT OUTER JOIN`과 `UNION ALL`은 **Preview**(스마트 튜닝 미지원). **가장 자주 바뀌는 테이블을 앞에** 두라고 안내하며, 다른 테이블이 바뀌면 뷰가 완전히 무효화된다.
- **불가 항목**: 윈도 함수, `ARRAY` 서브쿼리, 비결정 함수(`RAND()`, `CURRENT_DATE()`, `SESSION_USER()`, `CURRENT_TIME()`), 사용자 정의 함수, `TABLESAMPLE`, `FOR SYSTEM_TIME AS OF`, 생성형 AI 함수. `HAVING`·`ORDER BY`는 허용 패턴에 없다.
- **탈출구 — `allow_non_incremental_definition`**: `max_staleness`와 함께 쓰면 `OUTER JOIN`·`UNION`·`HAVING`·분석 함수 같은 SQL도 허용된다. 대신 **매번 전체 갱신**이고 스마트 튜닝이 안 되어 뷰를 직접 조회해야 하며, 생성 후 옵션을 바꿀 수 없다.
- **`max_staleness`(문서)**: 마지막 갱신이 허용 간격 안이면 기본 테이블을 읽지 않고 뷰 데이터를 반환한다. 아니면 뷰 데이터와 기본 테이블 변경분을 합친다. 3일 넘게 갱신이 없으면 질의가 실패한다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["뷰 정의 SQL"] --> C{"증분 가능한 형태?"}
  C -- 예 --> I["증분 갱신<br/>변경분만 반영"]
  C -- 아니오 --> N["거부"]
  N --> O["allow_non_incremental_definition<br/>전체 갱신으로 허용"]
```
```mermaid
flowchart LR
  OK["허용: SUM·COUNT·AVG·MAX…<br/>WHERE·GROUP BY·INNER 조인"] --> V["구체화 뷰"]
  NO["불가: 윈도 함수·RAND·UDF·FULL 조인"] -.-> V
```

## 예시
```sql
CREATE MATERIALIZED VIEW ds.daily_sales AS
SELECT DATE(ts) AS d, region, SUM(amount) AS total, COUNT(*) AS n
FROM ds.orders
GROUP BY d, region;
```
- 위 뷰에 `AVG(amount) OVER (...)`를 넣으면 윈도 함수라 증분 뷰로는 만들 수 없다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [증분 갱신](#incremental-refresh) | 변경분만 반영하는 갱신 방식 |
| SQL 제약 | 증분이 가능하도록 허용 문법을 제한 |
| [허용 최신성 지연](#max-staleness) | 얼마나 뒤처져도 되는지 |
| [뷰 vs 구체화 뷰](#view-vs-materialized-view) | 정의만 저장 vs 결과 저장 |

## 더 읽을거리
- [Create materialized views — BigQuery](https://docs.cloud.google.com/bigquery/docs/materialized-views-create) — 지원 SQL·옵션(직접 읽음)
