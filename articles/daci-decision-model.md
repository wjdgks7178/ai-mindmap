# DACI 의사결정 모델

> DACI는 **하나의 결정**을 내리는 데 필요한 역할을 Driver(추진자)·Approver(승인자)·Contributor(기여자)·Informed(통보 대상)로 나눈 틀이다. RACI가 "업무 수행"의 책임표라면 DACI는 "결정 하나"의 책임표다.

## 쉽게 말하면
회식 메뉴를 정할 때 "누가 후보를 모아 정리하나(Driver), 누가 최종 승인하나(Approver), 누구 의견을 듣나(Contributor), 누구에게 결과를 알리나(Informed)"를 먼저 정해 두면 결정이 늘어지지 않는다. 결정이 끝나면 이 표는 닫고, 실행 단계의 책임은 RACI 같은 다른 표로 옮긴다.

## 자세히
(Wikipedia "Responsibility assignment matrix"와 검색 결과 요약을 읽었다. DACI 부분의 상세는 Wikipedia에서 변형 목록으로만 확인했고, 나머지는 검색 요약이다.)
- **역할(문서)**: Driver, Approver(문서에서 Approvers로 표기), Contributors, Informed. Wikipedia는 DACI를 RACI의 **변형**으로 나열한다.
- **RACI와의 차이(검색 요약, 블로그 수준)**: DACI는 **결정 하나**를 위한 틀이고 RACI는 업무 전달(delivery)을 위한 틀이다. 결정이 내려지면 DACI를 닫고 실행은 RACI로 옮기는 흐름이 흔하다는 설명이 있다.
- **매핑은 해석이 갈린다(검색 요약)**: 어떤 글은 Driver를 RACI의 Accountable에 비유하고, 다른 글은 Approver를 Accountable에 비유한다. **어느 쪽이 맞는지 정설이 없으니** 조직 안에서 정의를 문서로 못박아야 한다.
- **쓰는 법(일반 원칙)**: ① 결정 문서에 DACI 4칸을 맨 위에 적는다 ② Approver는 한 명으로 정한다(RACI의 A 한 명 관례와 같은 이유, [업무당 A 한 명](#one-accountable-rule)) ③ 기한(언제까지 결정)을 같이 적는다 ④ 결정 결과를 Informed에게 알리고 실행 책임은 [RACI](#raci-data-responsibility)로 넘긴다.
- **데이터 영역의 활용(일반 원칙)**: "새 데이터셋 접근을 허용할지", "개인정보 항목을 수집 범위에 넣을지" 같은 **일회성 결정**에 DACI가, 그 결정 뒤의 상시 운영(권한 부여·삭제 실행)에 RACI가 맞는다.

## 그림으로 보기
```mermaid
flowchart LR
  D["Driver<br/>안건 추진"] --> C["Contributors<br/>의견 제공"]
  C --> A["Approver<br/>최종 결정"]
  A --> I["Informed<br/>결과 통보"]
```
```mermaid
flowchart TD
  Q["결정이 필요"] --> DA["DACI로 결정"]
  DA --> R["결정 완료"]
  R --> RA["RACI로 실행 책임 배정"]
```

## 예시
- 안건: "고객 문의 로그를 모델 학습에 쓸까?" Driver=데이터 PM, Approver=개인정보 책임자, Contributors=법무·보안·현업, Informed=전 팀. 결정 후 마스킹 실행은 RACI에서 R=데이터 엔지니어로 배정.
- 교육 소재: 같은 안건을 DACI와 RACI로 각각 적어 보게 하고 두 표의 목적 차이를 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RACI | 업무마다 책임자를 배정(Responsible·Accountable·Consulted·Informed) |
| DACI | 결정 하나의 역할 배정(Driver·Approver·Contributors·Informed) |
| [RASCI](#rasci-support-role) | RACI에 Support를 더한 변형 |
| [업무당 A 한 명](#one-accountable-rule) | 승인자를 한 명으로 두는 관례 |

## 더 읽을거리
- [Responsibility assignment matrix — Wikipedia](https://en.wikipedia.org/wiki/Responsibility_assignment_matrix) — DACI 등 변형 목록(직접 읽음)
- [RACI vs DACI vs RAPID — Quire 블로그](https://quire.io/blog/p/raci-daci-rapid-ownership-frameworks.html) — 비교 글(검색 결과로 확인, 본문은 열지 않음)
