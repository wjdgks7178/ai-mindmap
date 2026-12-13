# 집계 스케치 저장

> BigQuery 구체화 뷰에서 `AVG`, `ARRAY_AGG`, `APPROX_COUNT_DISTINCT`는 결과 숫자 하나가 아니라 **내부 스케치(중간 상태)** 를 저장한다. 그래야 새 데이터가 들어올 때 처음부터 다시 계산하지 않고 이어서 합칠 수 있다.

## 쉽게 말하면
평균을 구하려면 "평균값 하나"만 적어 두면 안 된다. 새 점수가 들어왔을 때 평균을 고치려면 "합계와 개수"를 알아야 한다. 구체화 뷰는 이런 **고치기 위한 재료**를 같이 보관한다. 그래서 보이는 결과보다 저장 공간을 더 쓸 수 있다.

## 자세히
(BigQuery 문서 "Introduction to materialized views"의 유지보수 과금 절을 직접 읽었다. 스케치의 내부 구조는 문서에 없다.)
- **문서의 사실**: 뷰에 저장된 바이트에 대해 저장 비용이 청구된다. **`AVG`, `ARRAY_AGG`, `APPROX_COUNT_DISTINCT`** 에서는 저장되는 데이터가 **내부 스케치**이며 **`BYTES`로 계산**된다.
- **이유(해석, 일반 지식)**: `AVG`는 합과 개수가 있으면 증분으로 합칠 수 있고, `APPROX_COUNT_DISTINCT`는 HyperLogLog류 근사 구조를 합칠 수 있다. "이어서 합칠 수 있는 중간 상태"를 보관하는 것이 증분 갱신의 전제다. 문서는 구체 구조를 설명하지 않아 이 설명은 일반 원칙이다.
- **허용 집계와의 연결**: 증분 뷰가 허용하는 집계 함수 목록에 `HLL_COUNT.INIT`, `MAX`, `MIN`, `SUM`, `COUNT` 등이 있다([SQL 제약](#mv-supported-sql-limits)). 단순 합산형(`SUM`, `COUNT`)은 합치기 쉽고, `AVG`·근사 고유 수는 중간 상태가 필요하다.
- **쓰는 법(일반 원칙)**: 저장량이 걱정되면 집계 열 수와 그룹 키 카디널리티를 줄이고, 뷰의 실제 저장 크기를 테이블 메타데이터(`INFORMATION_SCHEMA`의 저장 정보)로 확인한다. 이 글은 크기를 측정하지 않았다.
- **사용자에게 보이는 값**: 조회하면 스케치가 아니라 최종 평균·근사 개수로 보인다(일반 동작).

## 그림으로 보기
```mermaid
flowchart LR
  N["새 행 도착"] --> M["스케치에 합치기"]
  S["저장된 스케치<br/>합·개수 등"] --> M
  M --> S2["갱신된 스케치"]
  S2 --> R["조회 시 평균·근사 개수로 변환"]
```
```mermaid
flowchart TD
  A["SUM·COUNT"] --> A1["값 하나로 합치기 쉬움"]
  B["AVG·ARRAY_AGG·APPROX_COUNT_DISTINCT"] --> B1["내부 스케치 저장<br/>BYTES로 계산"]
```

## 예시
```sql
CREATE MATERIALIZED VIEW ds.user_stats AS
SELECT user_id, AVG(amount) AS avg_amt, APPROX_COUNT_DISTINCT(item_id) AS items
FROM ds.orders GROUP BY user_id;
```
- 사용자가 수천만 명이면 그룹마다 스케치가 저장되므로 저장 비용이 결과 크기보다 커 보일 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스케치 | 합쳐 갈 수 있는 중간 상태 |
| 결과값 | 조회 시 보이는 최종 숫자 |
| [증분 갱신](#incremental-refresh) | 스케치를 합쳐 가는 갱신 |
| [SQL 제약](#mv-supported-sql-limits) | 어떤 집계가 허용되는지 |

## 더 읽을거리
- [Introduction to materialized views — BigQuery](https://docs.cloud.google.com/bigquery/docs/materialized-views-intro) — 저장 비용과 스케치 언급(직접 읽음)
