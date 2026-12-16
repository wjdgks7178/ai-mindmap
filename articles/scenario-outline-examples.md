# 시나리오 개요와 예시표

> Gherkin에서 **같은 흐름의 시나리오를 값만 바꿔 여러 번** 돌리는 템플릿(Scenario Outline)과 그 값 표(Examples). 복사·붙여넣기를 줄인다.

## 쉽게 말하면
계산기 검수 시트에 "2+3=5", "10+7=17"을 줄마다 문장으로 쓰는 대신, "□ + □ = □"라는 틀 하나와 숫자 표를 만드는 것이다. 틀은 한 번, 값은 행으로 추가한다.

## 자세히
(Cucumber Gherkin 레퍼런스, 2026-12-16 확인.)
- `Scenario Outline`의 단계는 **템플릿**이며 직접 실행되지 않는다. 자리표시자는 `< >`로 쓰고, 아래 `Examples` 표의 **머리글**과 이름이 같아야 한다.
- 표의 **데이터 행마다 한 번씩** 실행된다(머리글 행 제외). 케이스 추가 = 행 추가.
- 장점: 비슷한 시나리오를 하나로 합쳐 읽기 쉽고 유지보수가 쉽다. 경계값·표 형태 규칙(등급, 요금 구간)에 적합.
- 주의: 행이 수십 개로 늘면 오히려 읽기 어려워진다. 서로 다른 행동은 별도 시나리오로 나눈다(일반 권고).
- AI 에이전트 활용(의견): 요구사항에서 시나리오 한 개를 쓴 뒤 에이전트에게 경계값 행을 추가하게 시키면 좋다. 단, 기대값 열은 사람이 검수해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  T["Scenario Outline<br/>단계 템플릿"] --> E["Examples 표"]
  E --> R1["행1 → 실행"]
  E --> R2["행2 → 실행"]
  E --> R3["행3 → 실행"]
```

## 예시
```gherkin
Scenario Outline: 오이 먹기
  Given there are <start> cucumbers
  When I eat <eat> cucumbers
  Then I should have <left> cucumbers

  Examples:
    | start | eat | left |
    |    12 |   5 |    7 |
    |    20 |   5 |   15 |
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Scenario | 값이 고정된 시나리오 하나 |
| Scenario Outline | 템플릿 + 값 표 |
| Background | 모든 시나리오 공통 준비 단계 |

## 더 읽을거리
- [Gherkin Reference — Scenario Outline](https://cucumber.io/docs/gherkin/reference/) — 문법과 예제.
