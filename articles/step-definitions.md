# 단계 정의 (Step Definitions)

> Gherkin 시나리오의 **한 문장(step)을 실제 코드에 연결하는 함수.** 문장과 일치하는 **표현식(expression)** 을 붙여 두면, 시나리오를 실행할 때 Cucumber가 맞는 함수를 찾아 실행한다.

## 쉽게 말하면
식당 주문서의 "매운맛으로 2개"라는 줄(시나리오 문장)을 주방의 담당 요리사(코드)에게 연결하는 접수 표다. 문장에서 숫자·단어를 뽑아 요리사에게 넘겨 준다.

## 자세히
(Cucumber 공식 문서 "Step definitions"를 2026-12-13에 읽었다. 문서에는 `{string}`, 미정의(undefined) 단계 스니펫, 재사용 요령은 나오지 않았다.)
- **정의(문서)**: 단계 정의는 **표현식과 함께 하나 이상의 Gherkin 단계에 연결되는 메서드**다. Cucumber가 시나리오의 단계를 실행할 때 일치하는 단계 정의를 찾아 실행한다. 예: 단계 "I have 48 cukes in my belly"는 표현식 `I have {int} cukes in my belly`와 일치한다.
- **표현식 종류(문서)**: **정규식** 또는 **Cucumber Expression**. 정규식을 쓰면 각 캡처 그룹이 메서드의 인자로 전달된다. 문서의 예는 Cucumber Expression을 쓴다.
- **파라미터 타입(문서)**: 캡처 그룹이 등록된 파라미터 타입의 정규식과 맞으면 Cucumber가 텍스트를 **변환**해 넘긴다. 내장 `{int}`는 `\d+`를 쓰고 `48`이 정수로 도착한다.
- **언어(문서)**: Java, Kotlin, Scala, Ruby, JavaScript 예가 있다. JavaScript에서는 다음처럼 쓴다.
  ```js
  Given('I have {int} cukes in my belly', function (cukes) { /* cukes는 숫자 */ });
  ```
- **선언적 시나리오와의 분업(해석)**: 시나리오 문장은 `Bob이 로그인한다`처럼 행동을 쓰고, 클릭·입력 같은 기계적 조작은 단계 정의 안에 숨긴다([선언적 vs 명령적](#declarative-vs-imperative-scenarios)). UI가 바뀌면 단계 정의만 고치면 된다.
- **작성 요령(일반 원칙)**: 한 단계 정의는 한 가지 일만 하고, 표현식은 너무 일반적이지 않게(다른 단계와 겹치지 않게) 쓴다. 두 정의가 같은 문장에 일치하면 모호함 오류가 난다.
- **AI와 함께(해석)**: 모델에게 시나리오를 주고 "이 단계 정의 코드를 써라"라고 시킬 수 있지만, 단계 정의가 **실제로 검증(단언)을 하는지** 사람이 확인해야 한다. 아무것도 검증하지 않고 통과하는 테스트가 되면 시나리오는 있어도 보장은 없다.

## 그림으로 보기
```mermaid
flowchart LR
  S["Gherkin 문장<br/>I have 48 cukes"] --> E["표현식 일치<br/>{int}"]
  E --> F["단계 정의 함수 실행"]
  F --> C["앱 조작·단언"]
```
```mermaid
flowchart TD
  G["시나리오: 행동 서술"] --> D["단계 정의: 조작 코드"]
  D --> A["애플리케이션"]
```

## 예시
```js
const { Given, When, Then } = require('@cucumber/cucumber');

Given('고객이 {int}일 전에 상품을 구매했다', function (days) {
  this.order = createOrder({ daysAgo: days });
});
When('고객이 환불을 요청한다', function () { this.result = refund(this.order); });
Then('결제 금액 전액이 환불된다', function () { assert.equal(this.result.amount, this.order.amount); });
```
- 시나리오 한 줄 `Given 고객이 3일 전에 상품을 구매했다`는 위 첫 함수에 연결되며 days=3이 정수로 전달된다.
- 교육 소재: 시나리오 문장 3줄에 대응하는 표현식을 직접 써 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Gherkin](#gherkin) | 사람이 읽는 시나리오 문법 |
| 단계 정의 | 문장을 코드에 연결하는 접착제 |
| [Given-When-Then](#given-when-then) | 문장의 세 역할. 단계 정의는 Given/When/Then 모두에 쓰임 |
| 단위 테스트 | 코드 단위를 직접 호출. 단계 정의는 시나리오 문장에서 호출 |

## 더 읽을거리
- [Step Definitions (Cucumber)](https://cucumber.io/docs/cucumber/step-definitions/) — 표현식, 파라미터 타입, 언어별 예(직접 읽음).
