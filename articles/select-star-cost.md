# SELECT * 의 비용

> `SELECT *`는 **쓰지 않을 열까지 전부 읽고 결과로 만들어** 낸다. 컬럼형 저장소(BigQuery·Parquet 기반 엔진)에서는 읽는 열 수가 곧 비용이라, 필요한 열만 적는 습관이 가장 싼 최적화다.

## 쉽게 말하면
식당에서 "메뉴판 전부 주세요"라고 주문한 뒤 한 접시만 먹는 것과 같다. 만드는 비용과 나르는 수고는 전부 치른다. "한 접시만 포장해 주세요"라고 해도(LIMIT) 주방은 이미 모든 음식을 만든 뒤일 수 있다.

## 자세히
(Google Cloud BigQuery 문서 "Optimize query computation / input data"와 "Best practices for controlling costs"를 직접 읽었다. BigQuery 기준이며 다른 엔진은 과금·최적화 방식이 다르다.)
- **무엇이 낭비인가(문서)**: "필요한 열만 질의해 projection을 통제하라." "필요 이상의 열은 **I/O와 구체화(결과 쓰기)** 에 낭비를 낳는다."
- **LIMIT은 구원이 아니다(문서)**: "`SELECT *` 질의에 `LIMIT`을 붙여도 읽는 데이터 양은 변하지 않는다." 테이블 전체 바이트에 과금되고 무료 한도에도 반영된다. 비용 문서는 **클러스터링 안 된 테이블**에서 LIMIT이 읽는 양에 영향이 없고, **클러스터링된 테이블**에서는 스캔 바이트를 줄일 수 있다고 구분한다.
- **`SELECT * EXCEPT`(문서)**: 열이 많고 몇 개만 빼고 싶을 때 `SELECT * EXCEPT (col1, col2)`로 읽는 양을 크게 줄일 수 있다. 다만 새 열이 생기면 자동으로 포함되므로 안정적인 질의는 열을 명시하는 편이 안전하다(일반 원칙).
- **미리보기는 무료(문서)**: 데이터를 훑어볼 때는 질의 대신 콘솔 Preview 탭, `bq head`, `tabledata.list`를 쓴다. 과금도 한도 소모도 없다.
- **외부 Parquet/ORC(문서)**: 읽은 열만 과금된다. 이 문서들은 네이티브 테이블의 컬럼형 원리를 따로 설명하지 않는다.
- **가장 큰 열이 문제(해석)**: 문자열·JSON·배열 같은 큰 열이 섞인 테이블에서 `SELECT *`는 가장 무거운 열까지 읽는다. 열 수가 아니라 **열의 바이트 크기**가 비용이다. 같은 원리의 측정은 [열 가지치기](#column-pruning) 글에 있다.

## 그림으로 보기
```mermaid
flowchart LR
  T["테이블: id, user, amount, 큰 JSON"] --> A["SELECT *"]
  T --> B["SELECT id, amount"]
  A --> A1["모든 열 읽기·결과 쓰기<br/>비용 큼"]
  B --> B1["필요한 열만<br/>비용 작음"]
```
```mermaid
flowchart TD
  Q["SELECT * LIMIT 10"] --> N["클러스터링 안 된 테이블:<br/>전체 바이트 과금"]
  Q --> C["클러스터링된 테이블:<br/>스캔이 줄 수 있음"]
```

## 예시
```sql
-- 나쁜 예: 큰 열까지 전부
SELECT * FROM `proj.ds.events` LIMIT 100;

-- 좋은 예: 필요한 열만
SELECT user_id, amount FROM `proj.ds.events` WHERE event_date = '2026-12-01';
```
- 처음 훑어볼 때는 질의 대신 Preview 탭을 쓴다.
- 교육 소재: 같은 질의를 `SELECT *`와 열 지정으로 돌려, 질의 전 예상 처리 바이트를 비교해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [열 가지치기](#column-pruning) | 필요한 열만 읽는 최적화(엔진이 하는 일) |
| `SELECT *` | 가지치기 대상이 없어 전부 읽음 |
| `LIMIT` | 결과 행 수 제한. 읽는 양은 그대로일 수 있음 |
| [파티션 프루닝](#data-partitioning-pruning) | 행 쪽 범위를 줄임 |

## 더 읽을거리
- [Optimize query computation (input data) — BigQuery](https://docs.cloud.google.com/bigquery/docs/best-practices-performance-input) — SELECT *·EXCEPT·LIMIT(직접 읽음)
- [Controlling costs in BigQuery](https://docs.cloud.google.com/bigquery/docs/best-practices-costs) — LIMIT과 클러스터링, 미리보기(직접 읽음)
