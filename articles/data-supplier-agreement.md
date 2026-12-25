# 데이터 공급 합의

> 데이터 공급 합의는 데이터를 만들어 주는 쪽(생성자·공급자)과 쓰는 쪽(소비자) 사이에 **데이터의 형식·품질·제공 수준·책임자**를 문서로 약속해 두는 것이다. 요즘은 이를 기계가 읽는 **데이터 계약(data contract)** 으로 쓰는 시도가 늘고 있다.

## 쉽게 말하면
식자재 납품 계약에 "매일 아침 6시까지, 신선도 기준, 불량 시 교체"가 적혀 있듯, 데이터도 "스키마, 결측 허용 한도, 갱신 주기, 문제 생기면 누구에게 연락"을 미리 정한다. 합의가 없으면 상류가 몰래 컬럼을 바꿔도 하류가 망가진다.

## 자세히 (Open Data Contract Standard 문서 직접 읽음)
- **ODCS(Open Data Contract Standard)**: 데이터 계약을 **YAML**로 쓰는 키·값을 정의한 표준으로, 플랫폼에 종속되지 않게 설계됐다. 계약은 15개 섹션으로 구성된다 — Fundamentals(기본 정보), **Schema**(구조), **Data Quality**(품질 정의), **SLA**(서비스 수준), Support & Communication Channels(지원 채널), **Team·Roles**(사람·책임), 그 밖에 Context, References, Pricing, Infrastructures & Servers, Custom Properties, Authoritative Definitions, Tags, Variables. v3.1.0부터 섹션별 페이지로 나뉜다.
- **품질 검사 필드(Data Quality 페이지)**: `id`, `name`, `type`(library/text/sql/custom), `metric`(예: `nullValues`, `missingValues`, `invalidValues`, `duplicateValues`, `rowCount`), 비교 연산자(`mustBe`, `mustBeLessThan`, `mustBeBetween` 등), `unit`(rows/percent), `dimension`(accuracy·completeness·uniqueness 등), `severity`, `businessImpact`, `scheduler`+`schedule`(예: cron). 예: `order_id`에 널 0행(`nullValues mustBe 0`), 널 1% 미만, 복합키 `[tenant_id, order_id]` 중복 0, 행 수 100~120.
- **SLA 속성(SLA 페이지)**: Data QoS 주기율표를 따르길 권장한다. availability, throughput, errorRate, generalAvailability, endOfSupport, endOfLife, **retention**, **frequency**(갱신 빈도), **latency**(지연, freshness보다 권장), timeToDetect, timeToNotify, timeToRepair. 각 항목에 `property`·`value`(·`unit`·`element`)를 쓴다. 예: `latency 4 d`, `retention 3 y`.
- **데이터 합의 설계 팁(해석)**
  1. 생성자가 *지킬 수 있는* 약속만 한다(검증 가능한 지표).
  2. 변경 절차(스키마 변경 사전 공지 기간)를 SLA에 넣는다.
  3. 위반 시 알림·대응 시간(timeToDetect/Notify/Repair)과 연락처를 둔다.
  4. 소비자가 자동 검증(스키마 검사·품질 검사)을 CI에 건다.
- **한계**: 계약은 *약속*이지 강제가 아니다. 위반이 실제로 탐지·집행되는 도구와 문화가 필요하다. 표준 버전(v3.x)은 변하므로 사용 버전을 명시한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["공급자(생성자)"] -->|"계약: 스키마·품질·SLA"| C["소비자"]
  P --> V["자동 검증"]
  V -->|"위반 알림"| P
  V -->|"위반 알림"| C
```
```mermaid
flowchart TD
  D["데이터 계약 YAML"] --> S["Schema"]
  D --> Q["Data Quality"]
  D --> L["SLA"]
  D --> T["Team·Roles·Support"]
```

## 예시
```yaml
quality:
  - metric: nullValues
    mustBe: 0
    unit: rows
    dimension: completeness
slaProperties:
  - property: latency
    value: 4
    unit: d
  - property: retention
    value: 3
    unit: y
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 데이터 공급 합의(계약) | 공급자-소비자 간 형식·품질·SLA 약속 |
| 데이터 카드 | 데이터셋을 설명하는 문서 |
| SLA | 계약 중 서비스 수준 부분 |
| [데이터 생성자 역할](#data-creator-role) | 계약을 지킬 책임 주체 |

## 더 읽을거리
- [Open Data Contract Standard — 개요](https://bitol-io.github.io/open-data-contract-standard/latest/) — 15개 섹션(직접 읽음).
- [ODCS — Data Quality](https://bitol-io.github.io/open-data-contract-standard/latest/data-quality/) — 품질 검사 필드(직접 읽음).
- [ODCS — SLA](https://bitol-io.github.io/open-data-contract-standard/latest/service-level-agreement/) — SLA 속성(직접 읽음).
