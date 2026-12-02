# RPC 스타일 vs REST

> RPC 스타일은 `/createOrder`, `/getUser`처럼 **동사(함수 이름)** 로 동작을 직접 호출하는 주소 설계이고, REST 스타일은 `/orders`, `/orders/1`처럼 **자원(명사)** 을 주소로 삼고 동작은 HTTP 메서드(GET·POST·PUT·DELETE)로 표현하는 설계다.

## 쉽게 말하면
식당에 전화해 "주문 넣기 해 주세요, 취소하기 해 주세요"처럼 직원에게 **동작**을 시키는 것이 RPC. 반면 "3번 테이블의 주문서"라는 **물건**을 가리키고 "보여 줘 / 바꿔 줘 / 없애 줘"라고 말하는 것이 REST다. 둘 다 쓸 수 있으나 일관성이 중요하다.

## 자세히
(Microsoft Azure Architecture Center "Web API design best practices" 직접 확인 2026-12. 이 문서는 REST 쪽 관점의 가이드라서 RPC의 장점은 상대적으로 적게 다룬다.)
- **REST 자원 기반 설계(문서)**: 자원 URI는 가능하면 **명사**로 만든다. `https://api.contoso.com/orders`는 좋고 `.../create-order`는 피하라고 한다. 동작은 HTTP 메서드가 이미 암시한다. 컬렉션은 복수 명사(`/customers`), 항목은 `/customers/5`처럼 계층으로 두면 직관적이고 프레임워크 라우팅(`/customers/{id}`)과도 잘 맞는다.
- **메서드 규칙(문서 표)**: `/customers`에 POST는 새 고객 생성, GET은 전체 조회, `/customers/1`에 GET은 고객 1 조회, PUT은 갱신, DELETE는 삭제. 구현할 메서드는 상황에 따라 선택한다.
- **관계는 단순하게(문서)**: `collection/item/collection`보다 복잡한 URI를 요구하지 않는 것이 좋다. 예: `/customers/1/orders`로 주문을 찾고 `/orders/99/products`로 이어 간다.
- **자원으로 안 맞는 동작도 있다(문서)**: 모든 연산이 자원에 대응하진 않는다. 이런 **비자원(nonresource)** 시나리오는 함수를 호출하고 결과를 돌려주는 요청으로 처리할 수 있다. 예: 계산기 API의 `/add?operand1=99&operand2=1`이 100을 돌려주는 식이다. 단 이런 URI는 **드물게** 쓰라고 한다. 즉 REST 가이드도 RPC 스타일을 예외로 허용한다.
- **리처드슨 성숙도 모델과 연결(문서)**: Level 0은 하나의 URI에 모든 동작을 POST(SOAP 같은 RPC형), Level 1은 자원별 URI, Level 2는 HTTP 메서드로 동작 표현. 많은 공개 API가 Level 2 근처다([HATEOAS](#hateoas-links)).
- **고르는 감각(이 지도의 정리)**: 데이터 중심 CRUD는 REST가 자연스럽고, "결제 승인", "메일 발송", "빌드 실행"처럼 **명령형 동작**은 `POST /payments/{id}/approve` 같은 하위 동작이나 RPC형 엔드포인트가 더 명확할 수 있다. 중요한 것은 한 API 안에서 규칙을 일관되게 쓰고 문서화하는 것이다. gRPC·JSON-RPC 같은 RPC 프레임워크는 이번에 확인하지 않았다.
- **에이전트 도구 설계**: LLM이 호출하는 도구는 동사형 이름(`search_orders`, `cancel_order`)이 의도를 드러내서 RPC에 가깝다. 내부 REST API 위에 의도 단위 도구를 얹는 방식도 흔하다([수다스러운 API](#chatty-api) 참고, 해석).

## 그림으로 보기
```mermaid
flowchart LR
  A["RPC: POST /createOrder"] --- B["REST: POST /orders"]
  C["RPC: GET /getOrder?id=1"] --- D["REST: GET /orders/1"]
  E["RPC: POST /deleteOrder"] --- F["REST: DELETE /orders/1"]
```
```mermaid
flowchart TD
  Q{"동작이 자원의 CRUD로 설명되나"} -->|예| R["REST 자원 설계"]
  Q -->|"아니오: 명령·계산"| P["비자원 엔드포인트 허용: 드물게"]
```

## 예시
주문 시스템에서 생성·조회·수정·삭제는 `/orders`와 `/orders/{id}`로 구현하고, "주문 취소"는 단순 삭제와 의미가 달라서 `POST /orders/{id}/cancel`처럼 명시적 동작 엔드포인트로 둔다. 팀 문서에 "CRUD는 REST, 상태 전이 명령은 하위 동작"이라고 규칙을 적었다(가상 규칙).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RPC 스타일 | 동사형 주소, 함수 호출 중심 |
| REST 스타일 | 명사 자원 + HTTP 메서드 |
| 비자원 엔드포인트 | REST 안의 예외적 함수형 주소 |
| [자원 이름 짓기](#rest-resource-naming) | 자원 주소를 명사·복수·계층으로 짓는 규칙 |

## 더 읽을거리
- [Web API design best practices (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — 명사 자원, HTTP 메서드, 비자원 시나리오(직접 확인).
