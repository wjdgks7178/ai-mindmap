# 수용 기준

> 수용 기준(acceptance criteria)은 **어떤 기능이 "완료되었다"고 인정받기 위해 충족해야 하는, 측정·검증 가능한 조건**이다. AI에게 일을 맡길 때는 "이 조건을 통과하면 끝"이라는 채점표 역할을 한다.

## 쉽게 말하면
이사 계약서의 "청소 완료" 기준을 "깨끗하게"가 아니라 "바닥에 머리카락 없음, 싱크대에 물때 없음, 창틀 먼지 없음"으로 적는 것이다. 누가 봐도 합격·불합격이 갈리면 AI도 사람도 같은 결과를 낸다.

## 자세히
(GitHub Spec Kit `spec-driven.md`, Cucumber Gherkin 문서 직접 확인, 2026-12-10.)
- **SDD(명세 주도 개발)에서의 위치**: AI와 대화로 막연한 아이디어를 PRD로 발전시키며 **엣지 케이스를 찾고 정확한 수용 기준을 정의**한다. "사용자 이야기는 API 엔드포인트가 되고, **수용 시나리오는 테스트가 된다**." 테스트가 코드 이후가 아니라 명세의 일부가 되어 구현과 테스트를 함께 만든다. 모든 기능은 **명확한 수용 기준을 가진 구체적인 사용자 이야기**로 거슬러 올라가야 한다(과잉 기능 방지).
- **좋은 수용 기준의 성질**: 테스트 가능하고 모호하지 않음, 성공 기준이 **측정 가능**. 명세 체크리스트의 항목이기도 하다("Requirements are testable and unambiguous", "Success criteria are measurable").
- **Gherkin(BDD) 형식**: `Feature`(기능 설명, 비즈니스 규칙 = 일반 수용 기준을 적는 곳), `Scenario`/`Example`, 단계 `Given`(전제) / `When`(행동) / `Then`(결과) / `And`·`But`. 예: Given 메이커가 단어 "silky"로 게임을 시작했다 / When 브레이커가 참가한다 / Then 브레이커는 5글자 단어를 추측해야 한다. 각 단계 문장은 **스텝 정의(코드)**와 연결돼 **실행 가능한 명세**가 된다. BDD는 구체적 실제 사례를 중심으로 협업해 비즈니스·기술 사이 간격을 줄이고 시스템 문서를 자동 검증한다.
- **쓰는 방법(일반)**: ① "빠르게" 대신 "95%의 요청이 2초 안에" 같은 수치 ② 정상·실패·경계 사례를 모두 ③ 한 기준에 한 가지 검증 ④ AI에는 "이 기준이 전부 통과할 때까지 반복하고 결과를 표로 보고하라"고 지시.
- **함정**: 구현 방법을 기준에 섞으면 명세가 기술에 묶인다(WHAT과 HOW 분리).

## 그림으로 보기
```mermaid
flowchart LR
  US["사용자 이야기"] --> AC["수용 기준<br/>측정 가능한 조건"]
  AC --> T["테스트 시나리오"]
  T --> I["구현"]
  I --> V{"모두 통과?"}
  V -->|"아니오"| I
  V -->|"예"| D["완료"]
```
```mermaid
flowchart TD
  G["Given 전제"] --> W["When 행동"]
  W --> T["Then 결과 확인"]
```

## 예시
```gherkin
Feature: 비밀번호 재설정
  Scenario: 유효한 이메일로 재설정 요청
    Given 가입된 이메일 "a@x.com"이 있다
    When 사용자가 재설정을 요청한다
    Then 10분 안에 재설정 링크 메일이 도착한다
  Scenario: 가입되지 않은 이메일
    When 사용자가 "no@x.com"으로 재설정을 요청한다
    Then 가입 여부를 알려 주지 않는 동일한 안내를 보여 준다
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 수용 기준 | 기능별 완료 조건(합격선) |
| [사용자 이야기](#user-story) | 누가 무엇을 왜 원하는지 한 문장 |
| [명세 체크리스트](#spec-checklist) | 명세 자체의 완결성 점검 |
| [좋은 명세 쓰는 법](#writing-good-specs) | 수용 기준을 포함한 명세 작성 요령 |

## 더 읽을거리
- [Spec-Driven Development (GitHub spec-kit)](https://github.com/github/spec-kit/blob/main/spec-driven.md) — 수용 기준과 테스트의 연결, 직접 읽음.
- [Gherkin Reference (Cucumber)](https://cucumber.io/docs/gherkin/reference/) — Given/When/Then 문법, 직접 읽음.
- [Behaviour-Driven Development (Cucumber)](https://cucumber.io/docs/bdd/) — BDD 개요, 직접 읽음.
