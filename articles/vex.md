# VEX

> Vulnerability Exploitability eXchange. 제품·구성 요소가 특정 알려진 취약점의 영향을 받는지(`not_affected`·`affected`·`fixed`·`under_investigation`)를 기계가 읽는 진술로 전하는 문서. SBOM에 나열된 부품 중 실제로 위험한 것만 가려내도록 돕는다.

## 쉽게 말하면
식품 원재료 목록(SBOM)에 "땅콩"이 있다고 모든 사람이 위험한 것은 아니다. VEX는 "이 제품은 땅콩이 들어갔지만 공정상 접촉이 없어 안전합니다"처럼 알려진 위험 요소에 대한 제조사의 공식 판정이다. 취약점 스캐너가 쏟아내는 경고 중 가짜 경보를 줄여 준다.

## 자세히
(출처: CISA "Minimum Requirements for Vulnerability Exploitability eXchange (VEX)"(2023-04, PDF 1~11쪽을 직접 읽음), 2026-12-04. 문서는 공식 CISA 정책이 아니며 표준 개발 절차를 거치지 않은 전문가 논의 결과라고 스스로 밝힌다.)
- **정의(문서)**: VEX는 소프트웨어 제품이나 구성 요소가 취약점과 관련해 어떤 **상태**인지를 나타낸다. 흔한 용도는 "이 소프트웨어는 이 취약점의 영향을 받는다/받지 않는다"를 알리는 것. 핵심은 취약점에 대한 제품·구성 요소의 상태를 전하는 **기계 판독 가능한 정보 모음**이다.
- **SBOM과의 관계**: SBOM·취약점 데이터베이스·보안 권고와 통합되도록 설계되었지만 그중 무엇도 필수로 요구하지 않는다. 공급자나 제3자가 작성할 수 있다.
- **구조**: VEX 문서(하나 이상의 VEX 진술을 담는 컨테이너) → 진술(statement): 한 취약점(`vul_id`)에 대한 하나의 상태(`status`)를 하나 이상의 제품(`product_id`)에 적용. 문서에는 ID·버전·작성자·최초 발행·최종 갱신 시각이 필요. 작성자 신원은 문서 서명과 암호학적으로 연결되는 것이 권장(SHOULD).
- **상태 4가지(필수 중 하나)**
  - `not_affected`: 완화 조치가 필요 없다. 영향 없음 설명이 필요 — **justification**(정당화) 또는 `impact_statement`.
  - `affected`: 작성자가 조치를 권고. `action_statement`(조치 설명)가 반드시 있어야 한다.
  - `fixed`: 나열된 제품에 수정이 들어 있다.
  - `under_investigation`: 조사 중이고 최종 상태는 아직 선언되지 않았다.
- **not_affected 정당화 값 5가지**: `component_not_present`(취약한 구성 요소가 제품에 없음), `vulnerable_code_not_present`(구성 요소는 있으나 취약한 코드가 빌드에서 제외됨), `vulnerable_code_not_in_execute_path`(코드는 있지만 호출·사용되지 않아 실행될 수 없음), `vulnerable_code_cannot_be_controlled_by_adversary`(코드가 쓰이지만 공격자가 통제할 수 없음), `inline_mitigations_already_exist`(우회·비활성화할 수 없는 내장 보호가 악용을 막음).
- **식별자**: 제품·취약점은 널리 알려진 식별자를 쓰도록 권장 — 취약점은 CVE, GSD(Global Security Database) 등. 제품·구성 요소는 SBOM 식별자 참조 권장.
- **현재 형식(문서)**: CSAF, CycloneDX, OpenVEX가 VEX 문서를 담거나 생성하는 데 쓰일 수 있다고 한다([CycloneDX](#cyclonedx)).
- **주의**: VEX는 불완전할 수 있고 명시되지 않은 기본 상태를 가정하지 않는다. 진술이 없으면 "영향 없음"이 아니라 "모름"이다.

## 그림으로 보기
```mermaid
flowchart TD
  S["SBOM: 부품 목록"] --> M["스캐너가 취약점 매칭"]
  M --> V["VEX 진술: 제품 X + 취약점 CVE-… + 상태"]
  V --> A{"상태"}
  A -->|"not_affected + 정당화"| N["조치 불필요"]
  A -->|"affected + action"| R["조치 권고"]
  A -->|"fixed"| F["수정 포함"]
  A -->|"under_investigation"| U["조사 중"]
```
```mermaid
flowchart LR
  J1["component_not_present"] --> NA["not_affected"]
  J2["vulnerable_code_not_present"] --> NA
  J3["vulnerable_code_not_in_execute_path"] --> NA
  J4["cannot_be_controlled_by_adversary"] --> NA
  J5["inline_mitigations_already_exist"] --> NA
```

## 예시
제품 A가 라이브러리 L 1.2를 포함하는데 CVE-XXXX가 L의 특정 함수에 있고 A는 그 함수를 호출하지 않는다 → VEX 진술: `product_id`=A, `vul_id`=CVE-XXXX, `status`=`not_affected`, `justification`=`vulnerable_code_not_in_execute_path`. 고객 스캐너의 경고를 이 진술로 걸러낼 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| VEX | 취약점이 이 제품에 영향을 주는지 진술 |
| [CycloneDX](#cyclonedx) / [SPDX](#spdx) | 부품 목록(SBOM)을 담는 표준 |
| 취약점 스캐너 결과 | 알려진 취약점 매칭(영향 여부 판단 전) |
| [SBOM 최소 요소](#sbom-minimum-elements) | SBOM에 꼭 있어야 할 정보 |

## 더 읽을거리
- [Minimum Requirements for VEX (CISA, 2023-04)](https://www.cisa.gov/resources-tools/resources/minimum-requirements-vulnerability-exploitability-exchange-vex) — 요소·상태·정당화(PDF를 직접 읽음).
- [CycloneDX Specification Overview](https://cyclonedx.org/specification/overview/) — VEX를 담는 형식 중 하나(열어서 확인).
