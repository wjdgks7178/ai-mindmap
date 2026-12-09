# 열 단위 계보

> 데이터셋(테이블) 수준이 아니라 **열(필드) 수준**에서 "출력 열 하나가 어떤 입력 열에서 어떤 변환을 거쳐 왔는지"를 추적하는 계보. 문제 열의 원인을 훨씬 정밀하게 좁힌다.

## 쉽게 말하면
요리 레시피에서 "수프 전체는 부엌에서 왔다"가 아니라 "수프의 짠맛은 간장 2스푼과 소금 한 꼬집에서 왔다"까지 아는 것이다. 맛이 이상할 때 어느 재료를 의심할지 바로 알 수 있다.

## 자세히
OpenLineage `columnLineage` 데이터셋 facet 문서(2026-12 열람)에서 확인했다.
- **구조**: 출력 열마다 `inputFields` 목록이 있고 각 항목은 원본의 `namespace`, `name`, `field`와 `transformations`를 가진다. 이름은 [계보 이름 규칙](#lineage-naming-conventions)을 따른다.
- **변환 정보**: `type`은 `DIRECT`(출력이 입력에서 파생) 또는 `INDIRECT`(입력이 출력에 영향만 줌), `subtype`은 `IDENTITY`, `TRANSFORMATION`, `AGGREGATION`, `SORT`, `FILTER` 등, 그 밖에 `description`, 마스킹 여부 `masking`(불리언)이 있다.
- **데이터셋 수준 의존**: `dataset` 배열은 개별 출력 열이 아니라 출력 데이터셋 전체에 영향을 주는 입력 필드(예: 정렬에 쓰인 열)를 담는다.
- **Spark의 표현 주의**: 기본 설정은 모든 의존을 `fields`에 넣어 거의 곱집합 수준의 `INDIRECT` 링크가 생긴다. `spark.openlineage.columnLineage.datasetLineageEnabled=True`로 더 간결한 표현을 쓰도록 문서가 권장한다.
- **활용(일반 정리)**: ① **원인 추적**: 모델 입력 특징 `late_ratio`가 이상하면 어떤 원천 열이 어떤 집계를 거쳤는지 본다 ② **영향 분석**: 원천 열을 바꾸면 영향 받는 하류 특징·대시보드를 열 단위로 열거([계보 영향 분석](#lineage-impact-analysis)) ③ **개인정보**: 민감 열이 어느 출력 열까지 퍼졌는지, 마스킹 표시가 있는지 확인 ④ **미사용 열 정리**.
- **한계**: 자동 추출은 SQL 분석 가능한 엔진·연동에 한정된다. 복잡한 UDF·동적 SQL은 정확하지 않을 수 있다. dbt는 `catalog.json`이 있을 때 스키마·열 계보를 낸다([Airflow·Spark·dbt 계보 연동](#lineage-integration-airflow-spark-dbt)).

## 그림으로 보기
```mermaid
flowchart LR
A["orders.paid_at"] -->|"DIRECT IDENTITY"| C["features.last_paid"]
B["orders.amount"] -->|"DIRECT AGGREGATION"| D["features.total_amount"]
E["orders.status"] -->|"INDIRECT FILTER"| D
F["users.email"] -->|"DIRECT masking=true"| G["features.email_hash"]
```

## 예시
```json
"columnLineage":{"fields":{"total_amount":{"inputFields":[
 {"namespace":"snowflake://acme-prod","name":"ML.RAW.ORDERS","field":"amount",
  "transformations":[{"type":"DIRECT","subtype":"AGGREGATION"}]},
 {"namespace":"snowflake://acme-prod","name":"ML.RAW.ORDERS","field":"status",
  "transformations":[{"type":"INDIRECT","subtype":"FILTER"}]}]}}}
```
(문서의 구조를 바탕으로 쓴 형식 예시.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 열 단위 계보 | 열이 어떤 열에서 왔나 |
| 테이블 단위 계보 | 테이블 간 흐름만 |
| DIRECT vs INDIRECT | 값이 파생됨 vs 영향만 줌(필터·정렬) |
| [OpenLineage facet](#openlineage-facets) | columnLineage는 그 한 종류 |

## 더 읽을거리
- [OpenLineage: Column Lineage Dataset Facet](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/) — fields, inputFields, transformations, dataset 의존
