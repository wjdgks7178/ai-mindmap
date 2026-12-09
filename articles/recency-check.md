# recency(최근성) 검사

> 테이블에서 가장 최신 행의 시각이 허용 시간 이내인지 확인하는 데이터 품질 검사. 도구에 따라 freshness(신선도), recency 등 다른 이름으로 불린다.

## 쉽게 말하면
냉장고 속 가장 새 우유의 날짜를 보고 "가장 최근 입고가 24시간 안인가?"를 점검하는 것이다. 가장 새 것이 너무 오래됐다면 입고 작업이 멈춘 것이다.

## 자세히
- **핵심 계산**: `검사 시각 − max(시각 열)`을 임계값과 비교한다([데이터 나이 지표](#data-age-metric)). 가장 새로운 행 하나만 보므로 "새 데이터가 들어오고 있는가"를 싸게 확인한다.
- **dbt 소스 신선도(문서 2026-12 열람)**: `freshness`에 `warn_after`·`error_after`(`count`, `period`)와 `loaded_at_field`를 지정하고 `dbt source freshness`(v2.0 이상은 `dbt freshness --resource-type source`)로 실행한다. 쿼리는 `max(loaded_at)`와 계산 시각을 비교한다. 큰 테이블은 `filter`로 스캔 범위를 줄인다. 자세한 설정은 [최신성 SLA](#freshness-sla).
- **SodaCL(검색 결과 요약 2026-12)**: `freshness(column) < 3d` 형식이며 `24h30m`처럼 단위를 섞을 수 있다. `scan time − max(column)`을 계산하고 TIMESTAMP·DATE 열에서 동작하며 시간대가 없으면 UTC로 본다.
- **이름이 도구마다 다르다**: 같은 검사가 freshness, recency, timeliness, currentness 등으로 불려 도구를 옮길 때 혼란이 생긴다([도구별 기능 이름 차이](#dq-tool-function-naming)).
- **한계**: ① 최신 행 하나만 신선해도 다른 파티션·엔티티는 낡았을 수 있다 ② 원천이 쉬는 날은 오경보 ③ `loaded_at`이 백필로 갱신되면 낡은 데이터가 신선해 보인다 ④ 사건 시각과 적재 시각 중 어느 열을 쓸지 정해야 한다([사건 시각 vs 적재 시각](#event-time-vs-ingestion-time)). 엔티티·파티션별 분포 점검을 병행한다.
- **짝이 되는 검사**: 행 수 이상(갑자기 줄거나 0), 널 비율, 스키마 변경 감지와 함께 "데이터가 들어오는가" 세트로 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
A["테이블"] --> B["max 시각 열"]
C["검사 시각"] --> D["차이 = 최근성"]
B --> D
D --> E{"허용 시간 이내?"}
E -->|"예"| F["통과"]
E -->|"아니오"| G["경고·오류 → 적재 작업 점검"]
```

## 예시
```yaml
# dbt
sources:
  - name: shop
    config:
      freshness:
        warn_after: {count: 6, period: hour}
        error_after: {count: 12, period: hour}
      loaded_at_field: _etl_loaded_at
```
```
# SodaCL 형식
checks for orders:
  - freshness(created_at) < 3h
```
(SodaCL 문장은 문서 형식을 바탕으로 쓴 예시이며 `< 3h` 자체는 확인하지 못했다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| recency 검사 | 최신 행이 허용 시간 이내인가 |
| [최신성 SLA](#freshness-sla) | 목적별 허용 지연의 약속 |
| 행 수 검사 | 건수가 기대 범위인가 |
| 가용성 검사 | 시스템이 응답하는가 |

## 더 읽을거리
- [dbt: Source freshness](https://docs.getdbt.com/docs/build/sources#source-data-freshness) — warn_after, error_after, loaded_at_field
- [SodaCL: Freshness checks](https://docs.soda.io/soda-documentation/soda-v3/sodacl-reference/freshness) — freshness 검사 문법
