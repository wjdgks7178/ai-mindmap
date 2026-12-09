# 최신성 SLA

> 데이터가 사용 목적에 따라 "최대 얼마나 오래된 것까지 허용하는지"를 정해 약속하고, 초과하면 경고·오류로 알리는 서비스 수준 목표. 데이터 나이(마지막 적재 후 경과 시간)를 이 약속과 비교한다.

## 쉽게 말하면
식당이 "샐러드 재료는 당일 아침, 소스는 3일 이내"처럼 용도별 신선도 기준을 정해 두고, 냉장고 라벨의 입고 시각을 매일 확인하는 것과 같다. 기준이 없으면 "신선한가?"의 답이 사람마다 다르다.

## 자세히
- **목적별로 달라진다**: 대시보드는 하루 지연도 괜찮지만 실시간 추천 특징은 수 분이 한도일 수 있다. 같은 테이블이라도 쓰임에 따라 SLA가 다르다(일반 설명). 특징 값에 대한 SLA 설계는 [특징 신선도 SLA](#feature-freshness-sla)가 다룬다.
- **데이터 나이 지표**: `now − max(loaded_at)`. 사건 시각과 적재 시각 중 어느 것을 쓸지 정해야 한다([사건 시각 vs 적재 시각](#event-time-vs-ingestion-time)).
- **도구 예: dbt 소스 신선도(공식 문서 2026-12 열람)**: 소스에 `freshness`(`warn_after`와 `error_after`, 각각 `count`와 `period`)와 `loaded_at_field`를 선언한다. 예: 소스 전체 기본값 경고 12시간, 오류 24시간, `orders` 테이블은 더 엄격하게 경고 6시간·오류 12시간으로 덮어쓰고, 신선도를 안 볼 테이블은 `freshness: null`로 건너뛴다. `warn_after`·`error_after`가 모두 없으면 계산하지 않고, `loaded_at_field`가 없으면(웨어하우스 메타데이터로 얻을 수 없는 한) 계산하지 않는다.
- **실행**: dbt v2.0 이상 `dbt freshness --resource-type source`, 이전 버전은 `dbt source freshness`(`--select source:jaffle_shop.orders`로 범위 지정). dbt는 `max(_etl_loaded_at)`와 계산 시각을 비교해 통과·경고·오류를 정한다. 큰 테이블은 `filter`로 WHERE 절을 붙여 스캔 비용을 줄인다. 결과는 `target/freshness.json`에 쓰인다.
- **설계 요령(일반 정리)**: ① 용도별 SLA를 문서화(소비자 합의) ② 경고와 오류 두 단계 ③ 적재 작업 성공 여부가 아니라 **데이터 자체의 나이**를 잰다(작업은 성공했는데 새 행이 없을 수 있다) ④ 지연 시 하류 작업을 막을지(게이트) 결정 ⑤ SLA 위반 통계를 주기적으로 검토.
- **한계**: `loaded_at_field`가 실제 적재 시각을 정확히 반영해야 한다. 재적재(백필)로 필드가 갱신되면 낡은 데이터가 신선하게 보일 수 있다([백필 누수](#backfill-leakage)와 관련).

## 그림으로 보기
```mermaid
flowchart LR
A["테이블 loaded_at 최대값"] --> C["나이 = 계산 시각 − 최대값"]
B["계산 시각"] --> C
C --> D{"SLA 비교"}
D -->|"warn_after 이내"| E["통과"]
D -->|"warn 초과"| F["경고"]
D -->|"error 초과"| G["오류·하류 중단"]
```

## 예시
```yaml
sources:
  - name: shop
    config:
      freshness:
        warn_after: {count: 6, period: hour}
        error_after: {count: 12, period: hour}
      loaded_at_field: _etl_loaded_at
    tables:
      - name: orders
```
`dbt source freshness`가 12시간 넘게 새 행이 없으면 오류를 낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 최신성 SLA | 허용 최대 지연 약속 |
| [데이터 나이 지표](#data-age-metric) | 그 지연을 재는 값 |
| 적재 작업 성공 | 작업이 끝났다는 뜻일 뿐 데이터가 신선하다는 보장은 아님 |
| 가용성 SLA | 서비스가 응답하는가(데이터 나이와 별개) |

## 더 읽을거리
- [dbt: Source freshness](https://docs.getdbt.com/docs/build/sources#source-data-freshness) — freshness, loaded_at_field, filter, 실행 명령
