# 상태에 따라 바뀌는 링크

> HATEOAS의 핵심은 응답에 **"지금 상태에서 할 수 있는 동작의 링크만"** 담는 것이다. 주문이 '접수' 상태면 취소 링크가 있고 '발송됨' 상태면 취소 링크가 사라진다. 클라이언트는 규칙을 외우지 않고 링크가 있는지만 본다.

## 쉽게 말하면
자판기에서 동전을 넣기 전에는 "음료 선택" 버튼이 꺼져 있고, 넣은 뒤에야 켜진다. 사용자는 "언제 눌러도 되는지" 규칙을 몰라도 **켜진 버튼만** 누르면 된다. 링크가 그 켜진 버튼이다.

## 자세히
(Martin Fowler의 "Richardson Maturity Model"과 Microsoft Azure "Web API Design Best Practices"의 HATEOAS 절을 2026-12-14에 읽었다.)
- **Fowler의 설명**: Level 3에서 응답에 **다음에 할 수 있는 동작의 링크**가 들어 있다. 예약 응답에는 취소나 검사 추가 링크가 있고, 서버가 URI를 바꿔도 링크를 따라가는 클라이언트는 깨지지 않는다.
- **Azure 문서의 설명**: 각 GET 응답은 요청한 객체와 직접 관련된 자원을 하이퍼링크로 찾을 수 있는 정보를 줘야 하고, 각 자원에서 가능한 연산을 설명해야 한다. 이 원칙이 **HATEOAS(Hypertext as the Engine of Application State)**이며 시스템은 사실상 **유한 상태 기계**이고 각 응답에 다음 상태로 가는 정보가 있다. 문서는 **반환되는 링크 집합이 자원의 상태에 따라 바뀔 수 있다**고 명시한다. 또한 HATEOAS를 모델링하는 범용 표준은 없고 예시는 하나의 독자적 해법일 뿐이라고 밝힌다.
- **문서의 링크 구조 예**: `links` 배열의 각 항목이 관계(`rel`), URI(`href`), HTTP 메서드(`action`), 지원 MIME 타입(`types`)을 담고, 자기 자신을 가리키는 `rel: "self"` 링크도 포함한다.
- **상태별 링크 설계(제안)**
  | 주문 상태 | 응답에 포함할 링크 |
  |---|---|
  | 접수 | self, pay, cancel |
  | 결제완료 | self, ship, cancel(조건부) |
  | 발송 | self, track |
  | 취소 | self |
  서버가 상태 규칙을 한 곳에서 관리하고 클라이언트는 `cancel` 링크의 **존재 여부**로 버튼을 표시한다.
- **효과(해석)**: ① 비즈니스 규칙이 서버에만 있어 클라이언트와 어긋나지 않는다. ② 서버가 URI나 전이 규칙을 바꿔도 클라이언트가 덜 깨진다. ③ 권한이 없는 동작은 링크를 빼서 숨길 수 있다(단, **실제 권한 검사는 서버가 반드시** 해야 한다).
- **한계(해석)**: 링크 형식이 표준화되어 있지 않아 클라이언트가 링크 구조를 이해해야 하고, 도입 사례가 많지 않다.

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> 접수: links self pay cancel
  접수 --> 결제완료: links self ship cancel
  결제완료 --> 발송: links self track
  접수 --> 취소: links self
```
```mermaid
flowchart LR
  S["서버: 상태 규칙 한 곳"] --> L["응답에 가능한 링크만"]
  L --> C["클라이언트: 링크 존재 여부로 UI 결정"]
```

## 예시
```json
{
  "orderId": 7, "status": "paid",
  "links": [
    {"rel":"self","href":"/orders/7","action":"GET"},
    {"rel":"ship","href":"/orders/7/ship","action":"POST"},
    {"rel":"cancel","href":"/orders/7/cancel","action":"POST"}
  ]
}
```
- 교육 소재: "할 수 있는 일만 보여 주는 UI"와 같은 원리를 API에도 적용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정적 링크 | 항상 같은 링크 목록 |
| 상태별 링크 | 상태에 따라 목록이 변함 |
| UI 버튼 숨김 | 보안이 아니라 편의. 서버 검증 필수 |
| [상태 전이 하위 동작](#state-transition-subresource) | 링크가 가리키는 명령 주소 |

## 더 읽을거리
- [Web API Design Best Practices — Implement HATEOAS (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — 상태에 따라 바뀌는 링크(직접 읽음).
- [Richardson Maturity Model (Martin Fowler)](https://martinfowler.com/articles/richardsonMaturityModel.html) — Level 3 링크(직접 읽음).
