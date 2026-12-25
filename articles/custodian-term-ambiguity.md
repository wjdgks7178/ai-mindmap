# custodian 용어의 기관별 차이

> "데이터 custodian(보관 책임자)"은 기관마다 **전혀 다른 사람**을 가리킨다. 어떤 곳에서는 데이터 공유·변경을 승인하는 국장급 임원이고, 어떤 곳에서는 서버·플랫폼을 운영하는 기술 책임자다. 직함이 같아도 정의 문서를 먼저 확인해야 한다.

## 쉽게 말하면
"관리자"라는 직함이 어느 회사에서는 부서장이고 어느 회사에서는 시스템 관리자인 것과 같다. 이름만 믿고 "그 사람이 승인해 주겠지" 하면 엉뚱한 사람에게 요청하게 된다.

## 자세히 (NSW 툴킷 Module 6, Queen's University 역할 페이지 직접 읽음)
| | NSW 정부 | Queen's University |
|---|---|---|
| 같은 이름 | **Data Custodian**(=Responsible Executive의 흔한 별칭) | **Data Custodian**(=IT System Owner) |
| 누구 | 보통 **국장(Director)급** 임원 | 시스템·플랫폼·서버를 관리하는 **기술 책임자** |
| 핵심 권한 | 데이터 변경·공유·오픈 데이터 공개를 **승인**하고 공유 조건 설정, 스튜어드 지명 | 보안·전송·저장 관리, **스튜어드의 결정에 따라** 비즈니스 규칙·비식별화 구현 |
| 위임 관계 | 최종 책임 임원(Data Sponsor/Owner)에게서 위임받음 | 데이터 트러스티·스튜어드와 협력 |
- **같은 일을 하는 다른 이름**: NSW의 스튜어드(운영 데이터 관리자)는 일상 관리와 접근 관문(gatekeeper)을 맡고, Queen's에는 트러스티가 스튜어드를 임명한다([데이터 게이트키퍼](#data-gatekeeper-role)).
- **혼동의 결과**: ① 접근 요청을 시스템 관리자에게 보내 승인을 받으려 함 ② 보안 구현 책임을 임원에게 묻고 임원은 모른다고 함 ③ 계약·협약서에 쓰는 "custodian" 의미가 달라 책임이 공백이 됨.
- **정리 요령(제안)**
  1. 문서·조직도에서 용어 옆에 *책임 내용*을 적는다("custodian(승인권자)" 또는 "custodian(기술 운영)").
  2. 가능하면 *승인 역할*과 *구현 역할*을 이름부터 다르게 쓴다.
  3. 외부 기관과 협약할 때 정의 조항에서 custodian의 뜻을 명시한다.
  4. 교육 자료에서 "표준 정의는 없다"고 알린다.
- **한계**: 위 두 기관 외의 정의는 이 글이 직접 확인하지 않았다. GDPR의 '컨트롤러'·'프로세서' 같은 법적 용어와도 별개다.

## 그림으로 보기
```mermaid
flowchart LR
  C["custodian"] --> N["NSW: 승인권자<br/>국장급 임원"]
  C --> Q["Queen's: IT System Owner<br/>기술 운영"]
```
```mermaid
flowchart TD
  R["요청 보내기 전"] --> D{"정의 문서 확인"}
  D -->|"승인 필요"| A["승인권자에게"]
  D -->|"구현 필요"| T["기술 운영자에게"]
```

## 예시
- 협력사와 데이터 공유 계약서에 "custodian은 데이터를 보관한다"라고만 쓰면 변경 승인 책임이 불명확하다 → "승인권자: ○○ 부서장 / 기술 운영자: ○○ 팀"으로 풀어 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| custodian(NSW) | 승인·조건 설정하는 임원 |
| custodian(Queen's) | 시스템을 운영하는 기술 책임자 |
| steward | 일상 관리·관문·품질 |
| [데이터 보관 책임자](#data-custodian) | 두 정의를 비교한 글 |

## 더 읽을거리
- [NSW Data Governance Toolkit — Module 6](https://www.data.nsw.gov.au/data-capability/data-governance-toolkit/module-6-assigning-roles-and-responsibilities) — Responsible Executive(흔히 custodian)와 승인 권한(직접 읽음).
- [Queen's University — Data Roles](https://www.queensu.ca/data-strategy-and-governance/roles) — Data Custodian = IT System Owner(직접 읽음).
