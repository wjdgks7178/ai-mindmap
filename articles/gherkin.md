# Gherkin

> Gherkin은 **Given(주어진 상태) / When(행동) / Then(기대 결과)** 같은 키워드로 요구사항을 일상 언어에 가깝게 쓰는 명세 문법이다. 사람이 읽을 수 있으면서 Cucumber·behave 같은 도구가 읽어 **자동 테스트로 실행**할 수 있다.

## 쉽게 말하면
"결제 금액이 10만원 이상이면 10% 할인"이라는 규칙을 회의에서 말로만 하면 사람마다 다르게 이해한다. 그래서 "장바구니가 10만원일 때, 결제하면, 9만원이 청구된다"처럼 **구체적인 장면**으로 적는다. 이 문장 형식이 Gherkin이고, 기계도 이 문장을 보고 시험을 돌린다.

## 자세히
(Cucumber 공식 Gherkin 레퍼런스 직접 읽음. 예제는 behave로 직접 실행해 통과를 확인, 2026-12-11.)
- **핵심 키워드**
  | 키워드 | 역할 |
  |---|---|
  | `Feature` | 문서의 첫 키워드. 관련 시나리오를 묶음(`.feature` 파일당 하나) |
  | `Rule` | 하나의 비즈니스 규칙을 보여 주는 시나리오 묶음(Gherkin 6에서 추가) |
  | `Example`/`Scenario` | 구체적 사례 하나 |
  | `Given`/`When`/`Then` | 시작 상태 / 행동 / 기대 결과 |
  | `And`/`But` | 앞 단계 이어 붙이기(`*`로 대체 가능) |
  | `Background` | 시나리오마다 먼저 실행되는 공통 Given |
  | `Scenario Outline` + `Examples` | `<자리표시자>` 템플릿과 데이터 표(행마다 한 번 실행) |
- **보조 요소**: 여러 줄 텍스트(Doc String, `"""`), 표(Data Table, `|`), 태그(`@`로 묶음 분류), 주석(`#`, 줄 맨 앞만). 70개가 넘는 언어로 키워드를 번역할 수 있고 첫 줄 `# language:`로 지정한다(기본 영어). 한국어 키워드도 쓸 수 있다.
- **직접 실행한 예(behave)**
  ```gherkin
  Feature: 장바구니 할인
    Rule: 10만원 이상이면 10% 할인
      Scenario Outline: 금액별 할인
        Given 장바구니 합계가 <합계>원이다
        When 결제 금액을 계산한다
        Then 결제 금액은 <결제>원이다
        Examples:
          | 합계   | 결제  |
          | 50000  | 50000 |
          | 100000 | 90000 |
  ```
  단계 정의(`@given('장바구니 합계가 {n:d}원이다')` 등)를 파이썬으로 연결하면 `2 scenarios passed, 6 steps passed`로 실행됐다. 즉 **문장 = 실행 가능한 테스트**다.
- **잘 쓰는 요령(일반)**: 구현 방식이 아닌 **업무 언어와 결과**를 쓴다("버튼 클릭" 대신 "주문을 확정한다"). 시나리오 하나는 규칙 하나만. 숫자·경계값은 `Examples` 표로. 이 문장들이 [수용 기준](#acceptance-criteria)의 실행 가능한 형태다.
- **AI 시대 활용**: 요구사항을 Gherkin으로 적어 두면 AI 코딩 에이전트에게 "이 시나리오를 통과하는 코드를 짜라"는 **검증 가능한 명세**를 줄 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
  F["Feature 기능"] --> R["Rule 규칙"]
  R --> S["Scenario 사례"]
  S --> G["Given 상태"]
  S --> W["When 행동"]
  S --> T["Then 결과"]
```
```mermaid
flowchart LR
  A["Gherkin 문장"] --> B["단계 정의 코드 연결"]
  B --> C["자동 실행"]
  C --> D["통과·실패 보고"]
```

## 예시
- 로그인: `Given 가입한 사용자가 있다` / `When 올바른 비밀번호로 로그인한다` / `Then 홈 화면이 보인다`.
- 비개발자 기획자가 시나리오를 읽고 "이건 우리 규정과 다르다"고 바로 지적할 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Gherkin | 사례를 쓰는 문법 |
| [BDD](#bdd) | 협업 방식(발견·정형화·자동화) |
| Cucumber·behave | Gherkin을 실행하는 도구 |
| [수용 기준](#acceptance-criteria) | 완료 조건. Gherkin으로 표현할 수 있음 |

## 더 읽을거리
- [Gherkin Reference (Cucumber)](https://cucumber.io/docs/gherkin/reference/) — 키워드와 문법, 직접 읽음.
- [Behaviour-Driven Development (Cucumber)](https://cucumber.io/docs/bdd/) — Gherkin이 쓰이는 맥락, 직접 읽음.
