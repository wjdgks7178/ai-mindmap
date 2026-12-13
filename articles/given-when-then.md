# Given-When-Then

> 요구사항을 **"이런 상황에서(Given) 이런 행동을 하면(When) 이런 결과가 나온다(Then)"** 세 칸으로 쓰는 시나리오 문장 구조. Gherkin 언어의 기본 단계(step)이며, 사람이 읽는 명세이면서 자동 테스트가 되기도 한다.

## 쉽게 말하면
요리 레시피의 "재료 준비 → 조리 → 완성 모습"과 같다. 재료를 어떻게 준비했는지(Given), 무엇을 했는지(When), 결과가 어떻게 되어야 하는지(Then)를 분리해서 쓰면, 읽는 사람 누구나 "무엇이 맞는 결과인지" 같은 그림을 갖는다.

## 자세히
(Cucumber 공식 문서의 Gherkin Reference와 BDD 소개 페이지를 2026-12-13에 읽었다.)
- **각 단계의 역할(Gherkin Reference)**
  - **Given**: 어떤 사용자·시스템 동작이 있기 전의 **초기 맥락**, 즉 "과거" 상태를 만든다. 시스템을 알려진 상태로 둔다.
  - **When**: **행동이나 사건**. 사용자가 무언가 하거나 다른 시스템이 트리거하는 것.
  - **Then**: **기대 결과**. 단계 정의(step definition)가 실제 결과가 기대와 맞는지 단언한다. 결과는 DB 레코드 같은 내부 상태가 아니라 **시스템 밖에서 관찰할 수 있는 것**으로 쓰라고 한다.
  - **And / But**: 앞 단계를 이어 읽기 좋게 하는 것일 뿐 의미는 바꾸지 않는다.
- **구조를 이루는 키워드**: `Feature`(기능 묶음), `Rule`(비즈니스 규칙 하나, Gherkin 6에서 추가), `Example`/`Scenario`(규칙의 구체적 예, 실행 가능한 테스트), `Background`(모든 시나리오 앞에서 반복되는 Given을 모음. Feature·Rule마다 하나), `Scenario Outline` + `Examples` 표(같은 시나리오를 값만 바꿔 반복).
  ```gherkin
  Scenario Outline: eating
    Given there are <start> cucumbers
    When I eat <eat> cucumbers
    Then I should have <left> cucumbers
    Examples:
      | start | eat | left |
      | 12    | 5   | 7    |
      | 20    | 5   | 15   |
  ```
- **BDD 안에서의 위치(Cucumber BDD 페이지)**: BDD는 비즈니스와 기술 팀 사이의 간극을 협업·작은 반복·시스템 동작과 대조되는 문서로 좁히려는 프로세스이며 세 활동이 반복된다. **Discovery**(예시 워크숍으로 "무엇을 할 수 있는가"), **Formulation**(예시를 Gherkin으로 적어 공통 이해 확인), **Automation**(각 예시를 구현 전엔 실패하는 테스트로 연결). Given-When-Then은 두 번째 활동의 표기 형식이다. 이 페이지는 Given-When-Then의 작성 가이드나 BDD의 기원(Dan North)은 다루지 않았다.
- **AI 코딩과의 연결(해석)**: 모델에게 "이 시나리오들을 통과하는 코드를 써라"라고 하면 모호한 요구보다 검증 가능한 목표가 생긴다. 시나리오가 곧 인수 기준이고 회귀 테스트가 된다([인수 기준](#acceptance-criteria), [Gherkin](#gherkin)).
- **자주 하는 실수(일반 원칙)**: Given에 행동을 섞기, Then에 내부 구현 상세 쓰기, 한 시나리오에 When을 여러 개 넣기.

## 그림으로 보기
```mermaid
flowchart LR
  G["Given<br/>초기 맥락"] --> W["When<br/>행동·사건"] --> T["Then<br/>관찰 가능한 결과"]
```
```mermaid
flowchart TD
  D["Discovery<br/>예시 워크숍"] --> F["Formulation<br/>Gherkin으로 작성"]
  F --> A["Automation<br/>자동 테스트 연결"]
  A --> D
```

## 예시
```gherkin
Feature: 환불
  Scenario: 7일 이내 환불
    Given 고객이 3일 전에 상품을 구매했다
    When 고객이 환불을 요청한다
    Then 결제 금액 전액이 환불된다
```
- AI에게 코딩을 시킬 때 이 시나리오 3~5개를 함께 주고 "모두 통과하도록 구현하고 테스트도 작성해 줘".
- 교육 소재: 업무 규칙(휴가 신청, 경비 승인)을 Given-When-Then 한 쌍으로 적어 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Gherkin](#gherkin) | 이 구조를 담는 문법 전체 |
| [BDD](#bdd) | 협업 프로세스. Given-When-Then은 그 표기 방식 |
| [인수 기준](#acceptance-criteria) | 완료 조건. 시나리오로 쓰면 검증 가능 |
| [TDD](#tdd) | 코드 단위 테스트 먼저. BDD는 동작 예시 중심 |

## 더 읽을거리
- [Gherkin Reference (Cucumber)](https://cucumber.io/docs/gherkin/reference/) — 키워드 정의와 예(직접 읽음).
- [Behaviour-Driven Development (Cucumber)](https://cucumber.io/docs/bdd/) — 세 활동 설명(직접 읽음).
