# 원천에서 고치기

> 데이터 오류를 받는 쪽(분석·모델 팀)에서 땜질하지 않고 **데이터를 만드는 쪽(생산자)에서 고치게 하는 원칙.** 땜질은 오류가 매번 되돌아오게 하고, 원천 수정은 한 번에 모든 소비자를 고친다.

## 쉽게 말하면
수도꼭지에서 흙탕물이 나오면 집집마다 정수기를 다는 대신 상수원의 필터를 고쳐야 한다. 집집마다 달면 비용이 크고, 새로 이사 온 집은 또 흙탕물을 마신다.

## 자세히
(Open Data Contract Standard 문서와 datacontract-cli 저장소 README를 2026-12-13에 읽었다. 두 자료 모두 "원천에서 고쳐야 한다"고 직접 주장하지는 않는다. 아래 원칙은 이 자료들이 보여 주는 도구에 대한 이 지도의 해석이다.)
- **왜 원천인가(일반 원칙)**
  - 소비자가 여럿이면 각자 같은 땜질을 반복한다(중복 비용).
  - 땜질 규칙은 생산자가 포맷을 바꾸면 조용히 깨진다.
  - 오류의 원인을 가진 쪽만 근본 수정을 할 수 있다.
- **원천 수정을 가능하게 하는 도구: 데이터 계약**
  - ODCS(Open Data Contract Standard)는 데이터 계약을 쓰는 YAML 규격이다. 문서에서 확인한 구성 요소: Fundamentals, Schema, Context, References, Data Quality, Support & Communication Channels, Pricing, Team, Roles, SLA, Infrastructures & Servers, Custom Properties, Authoritative Definitions, Tags, Variables(15개 절). 버전 번호는 페이지에서 확인하지 못했고 "v3.1.0부터 절마다 페이지가 나뉜다"는 언급만 있었다.
  - `datacontract-cli`(README 기준) 명령: `lint`(계약 파일 검증), `test`(스키마·품질 검사를 실제 데이터에 실행), `export`/`import`(SQL DDL·dbt·Avro·JSON Schema 등 변환), `breaking`(소비자 보장을 깨는 변경 표시), `changelog`. 파이프라인에서 `run.has_passed()`로 실패 시 중단·알림이 가능하다고 한다.
- **현장 절차(제안)**
  1. 이상을 발견하면 어느 단계에서 생겼는지 추적한다(계보).
  2. 생산자 팀에 재현 가능한 예제와 함께 이슈를 올린다.
  3. 계약에 그 규칙(허용값·필수 여부·길이)을 추가해 `test`가 다음엔 생산자 쪽에서 먼저 잡게 한다.
  4. 급할 때만 소비 쪽에 **임시 완충**(필터·기본값)을 두되 만료일과 원천 수정 이슈 링크를 남긴다.
- **한계**: 외부 공급사나 레거시 시스템은 고쳐 줄 수 없을 수 있다. 그때는 계약상 책임을 명시하고 소비 쪽 보정을 공식 단계로 문서화한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["생산자"] --> D["데이터 계약<br/>스키마·품질·SLA"]
  D --> T["계약 테스트"]
  T -->|"통과"| C["소비자"]
  T -->|"실패"| P
```
```mermaid
flowchart TD
  X["오류 발견"] --> Y{"고칠 수 있는 곳은?"}
  Y -->|"생산자"| Z1["원천 수정 + 계약에 규칙 추가"]
  Y -->|"외부·레거시"| Z2["소비 쪽 임시 완충<br/>만료일·사유 기록"]
```

## 예시
```bash
datacontract lint orders.odcs.yaml
datacontract test orders.odcs.yaml     # 실제 데이터에 스키마·품질 검사 실행
```
- 주문 테이블에 `status`가 "Cancelled"와 "canceled"로 섞여 들어오면, 분석팀이 매번 정규화하는 대신 계약에 허용값을 적고 주문 서비스가 하나로 통일한다.
- 교육 소재: "우리 부서가 받는 데이터의 생산자는 누구인가, 연락할 채널은 있는가"를 적어 보는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [스키마 고칠까 데이터 고칠까](#schema-vs-data-fix-decision) | 판단 흐름 전체. 원천 수정은 "데이터가 오류일 때"의 한 선택지 |
| [스키마 침식](#schema-erosion) | 원천을 안 고치고 검증만 느슨하게 만드는 반대 방향 |
| 소비 쪽 정제(ETL 보정) | 빠르지만 재발 가능. 임시 완충으로만 |

## 더 읽을거리
- [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/latest/) — 데이터 계약 YAML의 절 구성(직접 읽음).
- [datacontract-cli (GitHub)](https://github.com/datacontract/datacontract-cli) — lint·test·export·breaking 명령(직접 읽음).
