# INVEST 기준

> 좋은 사용자 스토리(백로그 항목)가 갖춰야 할 여섯 가지 성질의 머리글자: **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable.

## 쉽게 말하면
일감을 맡기기 전에 훑는 체크리스트다. "다른 일과 엉켜 있지 않나, 방법은 협의 가능한가, 누구에게 가치가 있나, 크기를 가늠할 수 있나, 충분히 작나, 끝났는지 확인할 방법이 있나."

## 자세히
(Wikipedia "INVEST (mnemonic)", 2026-12-16 확인. Bill Wake 작성.)
- **Independent**: 순서를 자유롭게 바꿀 수 있게 서로 독립적. 너무 얽혀 있으면 하나로 합친다.
- **Negotiable**: 스토리는 계약이 아니라 **대화의 초대**. 무엇을·왜는 적고 어떻게는 열어 둔다. 단, 열어 둘 것은 "방법"이지 "필요 자체"가 아니다.
- **Valuable**: 이해관계자에게 가치. 중간 단계라도 시연 가능한 진전이면 된다.
- **Estimable**: 크기를 추정할 수 있어야 한다(만들 때 추정할 필요는 없음). Wake는 이것이 "INVEST에서 가장 오용되는 부분"이라 했고, 다시 고른다면 E는 "External"이라 했다.
- **Small**: 며칠~길어야 몇 주. 어림 기준으로 한 반복(iteration)의 50%를 넘지 않게. 큰 것은 에픽이라 부르고 일정에 넣기 전에 쪼갠다.
- **Testable**: 테스트를 통과해야 완료. 테스트할 정보·접근이 없으면 그 반복에 넣기 부적절. TDD 팀에 특히 중요.
- AI 에이전트에게 일을 맡길 때도 쓸모 있다(의견): 작고 테스트 가능한 항목일수록 에이전트가 성공하기 쉽다.

## 그림으로 보기
```mermaid
flowchart TD
  S["스토리 초안"] --> I["Independent"]
  I --> N["Negotiable"]
  N --> V["Valuable"]
  V --> E["Estimable"]
  E --> Sm["Small"]
  Sm --> T["Testable"]
  T --> OK["개발 착수"]
```

## 예시
- "관리자 화면 전체 개편"(큼) → "관리자가 사용자 목록을 이름으로 검색한다"(작고 테스트 가능)로 쪼갠다.
- 인수 기준: "검색어 '김'을 입력하면 이름에 '김'이 들어간 사용자만 보인다".

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| INVEST | 스토리 품질 점검표 |
| [3C](#three-cs-user-story) | Card·Conversation·Confirmation, 스토리의 구성 |
| Definition of Done | 완료 판단 조건 |

## 더 읽을거리
- [INVEST (mnemonic) — Wikipedia](https://en.wikipedia.org/wiki/INVEST_(mnemonic)) — 여섯 기준과 비판.
