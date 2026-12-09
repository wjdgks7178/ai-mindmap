# Open Data Contract Standard

> **ODCS(Open Data Contract Standard)** 는 Bitol 프로젝트가 관리하는, 데이터 계약을 YAML로 적는 오픈 표준이다. 필수 필드·절 구조·품질 규칙·SLA 표기법을 정해 도구마다 계약 형식이 달라지는 것을 막는다.

## 쉽게 말하면
이사 계약서 양식이 집주인마다 다르면 읽고 비교하기 어렵다. 공통 양식(표준 계약서)이 있으면 어느 부동산에서도 같은 칸에 같은 내용을 적는다. ODCS는 데이터 계약의 공통 양식이다.

## 자세히
(Bitol 문서의 개요·기본 정보·데이터 품질·SLA 페이지를 직접 읽었다. 문서 속 예시값은 틀릴 수 있다고 문서가 밝힌다.)
- **구성**: 개요 페이지 기준 15개 절 — 기본 정보, 스키마, 맥락, 참조, 데이터 품질, 지원·소통 채널, 가격, 팀, 역할, SLA, 인프라·서버, 사용자 정의 속성, 권위 있는 정의, 태그, 변수. v3.1.0부터 절마다 페이지를 나눴다. 계약은 특정 플랫폼에 묶이지 않아야 하며, 동봉된 JSON Schema는 표준 자체가 아니고 충돌 시 표준 문서가 우선한다.
- **기본 정보 필드**: `apiVersion`(필수, 기본값 `v3.2.0`), `kind`(필수, `DataContract`만 허용), `id`(필수, 고유값), `version`(필수), `name`, `status`(예: `proposed`·`draft`·`active`·`deprecated`·`retired`), `domain`, `tenant`, `description`(`purpose`·`limitations`·`usage`). `dataProduct`는 v3.1.0부터 폐기 예정이라 새 계약에는 쓰지 않는다.
- **데이터 품질 절**: 규칙 유형 4가지 — `text`(사람이 읽는 문장), `library`(기본, 엔진이 이해하는 사전 정의 지표: `nullValues`·`missingValues`·`invalidValues`·`duplicateValues`·`rowCount`), `sql`(대상 서버 방언 쿼리, `{object}`·`{property}` 치환), `custom`(Soda·Great Expectations 등 엔진별 구현을 그대로 전달). 조건은 `mustBe`·`mustBeLessThan`·`mustBeBetween` 같은 연산자로 쓰고 `dimension`은 정확성·완전성·적합성·일관성·커버리지·적시성·유일성 7가지 중 고른다. 예: `nullValues`에 `mustBe: 0`, `rowCount`에 `mustBeBetween: [100, 120]`.
- **SLA 절**: `slaProperties` 아래 `property`·`value`·`unit`·`element` 등을 적는다. 속성 이름은 `availability`·`throughput`·`errorRate`·`generalAvailability`·`endOfSupport`·`endOfLife`·`retention`·`frequency`·`latency`(문서가 freshness보다 선호한다고 명시)·`timeToDetect`·`timeToNotify`·`timeToRepair` 등이다. `driver`로 규제·분석·운영 중 사유를 표시한다. 문서의 예시에 유효 값 목록에 없는 `timeOfAvailability`가 쓰이는 불일치가 있다.
- **도구와의 관계**: `datacontract` CLI가 ODCS를 네이티브로 지원한다([데이터 계약](#data-contract)).

## 그림으로 보기
```mermaid
flowchart TD
  ODCS["ODCS YAML"] --> F["기본 정보<br/>apiVersion·kind·id·version"]
  ODCS --> S["스키마"]
  ODCS --> Q["품질 규칙<br/>text·library·sql·custom"]
  ODCS --> L["SLA<br/>latency·retention..."]
```
```mermaid
flowchart LR
  T["text: 사람이 읽는 규칙"] --> LI["library: 표준 지표"]
  LI --> SQ["sql: 직접 쿼리"]
  SQ --> CU["custom: 엔진 구현"]
```

## 예시
- 품질 규칙 한 줄: `metric: nullValues`, `mustBe: 0`, `dimension: cp`로 "이 열은 결측 0건"을 선언. 같은 규칙을 여러 도구가 해석한다.
- 교육 소재: 같은 규칙을 library 방식과 sql 방식으로 각각 써서 이식성 차이를 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ODCS | 계약의 표준 YAML 형식 |
| [데이터 계약](#data-contract) | 개념. ODCS는 그 형식 중 하나 |
| [도구별 기능 이름 차이](#dq-tool-function-naming) | library 지표가 도구 이름 차이를 흡수하려는 시도 |

## 더 읽을거리
- [ODCS 개요](https://bitol-io.github.io/open-data-contract-standard/latest/) — 15개 절 구성(직접 읽음).
- [ODCS Fundamentals](https://bitol-io.github.io/open-data-contract-standard/latest/fundamentals/) — 기본 필드와 허용값(직접 읽음).
- [ODCS Data Quality](https://bitol-io.github.io/open-data-contract-standard/latest/data-quality/) — 규칙 유형과 지표(직접 읽음).
- [ODCS SLA](https://bitol-io.github.io/open-data-contract-standard/latest/service-level-agreement/) — SLA 속성(직접 읽음).
