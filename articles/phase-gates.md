# 사전 구현 게이트

> 구현을 시작하기 전에 **계획이 프로젝트 원칙(헌법)을 지키는지 체크리스트로 점검하는 관문**. Spec Kit에서는 "Phase -1 게이트"라 부르며, 통과하지 못하면 계획을 고치거나 예외를 문서로 정당화해야 한다.

## 쉽게 말하면
비행기 이륙 전 점검표와 같다. 활주로에 들어서기 전에 "연료 OK? 계기 OK? 관제 허가 OK?"를 확인하고, 하나라도 아니면 이륙하지 않는다. 코드를 짜기 전에 설계가 원칙에 맞는지 먼저 묻는 것이다.

## 자세히
(GitHub Spec Kit `spec-driven.md` 기준)
- **게이트의 위치**: 구현 단계 *이전*의 Phase -1. 헌법의 조항별로 짧은 질문 목록이 있다.
- **원문 체크리스트**:
  - Simplicity Gate (제7조): "Using ≤3 projects?", "No future-proofing?"
  - Anti-Abstraction Gate (제8조): "Using framework directly?", "Single model representation?"
  - Integration-First Gate (제9조): "Contracts defined?", "Contract tests written?"
- **연결된 조항**: 제7조 7.3 "초기 구현은 최대 3개 프로젝트, 추가 프로젝트는 문서화된 정당화 필요". 제8조 8.1 "프레임워크 기능을 감싸지 말고 직접 사용". 제9조는 실제 환경 테스트와 구현 전 계약 테스트를 요구한다.
- **효과(해석)**: 게이트는 AI가 계획을 세울 때 흔히 늘리는 복잡성(여러 프로젝트, 미래 대비, 추가 추상화)을 *사전에* 걸러 낸다. 사람이 계획서를 읽고 체크박스 하나하나를 확인하면 승인 과정이 구체적이 된다.
- **운영 요령(일반 관행)**: ① 게이트 질문을 예/아니오로 답할 수 있게 쓴다 ② "아니오"면 이유와 단순한 대안을 기록 ③ 예외 승인자를 지정 ④ 게이트 결과를 계획 문서에 남긴다.
- **한계**: 체크리스트는 형식만 채우는 의식이 될 수 있다. 질문이 프로젝트에 맞지 않으면 건너뛰는 습관이 생기므로 주기적으로 질문을 갱신한다(일반 경험).
- 관련 원칙: [라이브러리 우선](#library-first), [반추상화](#anti-abstraction), [계약 테스트](#contract-tests). 이들을 한곳에 모은 것이 [프로젝트 헌법](#sdd-constitution)이다.

## 그림으로 보기
```mermaid
flowchart TD
    P["계획 작성"] --> G1["Simplicity Gate"]
    G1 --> G2["Anti-Abstraction Gate"]
    G2 --> G3["Integration-First Gate"]
    G3 --> OK{"모두 통과?"}
    OK -->|"예"| I["구현 시작"]
    OK -->|"아니오"| R["계획 수정 또는 정당화 기록"]
    R --> P
```

```mermaid
flowchart LR
    C["헌법 조항"] --> Q["게이트 질문"] --> A["예/아니오 + 근거"]
```

## 예시
```
## Phase -1 Gates
- [ ] Using ≤3 projects?
- [ ] No future-proofing?
- [ ] Using framework directly?
- [ ] Single model representation?
- [ ] Contracts defined?
- [ ] Contract tests written?
```
- 교육 포인트: 업무 프로세스에서도 "착수 전 체크리스트"를 AI 도입 프로젝트 양식에 넣어 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사전 구현 게이트 | 계획이 원칙을 지키는지 *구현 전* 점검 |
| 코드 리뷰 | 구현 *후* 변경 사항을 검토 |
| CI 테스트 | 작성된 코드를 자동 검증 |
| [평가 게이트](#llm-call-evaluation-gate) | 복잡도를 올릴지 정하는 측정 기준 |

## 더 읽을거리
- [GitHub Spec Kit: spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md) — Phase -1 게이트 원문.
