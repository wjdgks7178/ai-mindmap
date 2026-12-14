# 상태 전이 하위 동작

> `POST /orders/{id}/cancel`처럼 **자원의 상태를 바꾸는 명령을 자원 아래의 하위 주소로** 표현하는 방식. 순수 REST의 "명사만" 원칙에서는 벗어나지만, 상태 전이(취소·승인·발송)를 명확히 드러내는 실용적 선택이다.

## 쉽게 말하면
주문서(자원)에 "취소" 도장을 찍는 창구를 따로 두는 것이다. 주문서를 통째로 고쳐 쓰게 하는 대신(`PUT /orders/7 {status: "cancelled"}`), "7번 주문 취소 창구"에 요청을 보낸다.

## 자세히
(Microsoft Azure Architecture Center "Web API Design Best Practices"와 Martin Fowler의 Richardson Maturity Model 글을 2026-12-14에 읽었다. 이 패턴의 명칭과 선택 기준은 이 지도의 정리다.)
- **순수한 방식(Azure 문서)**: URI는 **명사**로, 동작은 HTTP 동사로 나타낸다. 상태를 바꾸려면 자원의 일부를 **PUT/PATCH**로 갱신하는 것이 정석이다. PATCH는 부분 업데이트이며 잘못된 요청은 `400`, 현재 상태에서 적용할 수 없는 변경은 `409 Conflict`를 반환한다(문서의 상태 코드 표).
- **하위 동작 방식**: `POST /orders/{id}/cancel`, `POST /orders/{id}/ship`처럼 **상태 전이마다 하위 주소**를 둔다. 비자원 시나리오를 함수형 주소로 다루는 문서의 허용 범위와 맞닿지만 문서는 이런 형태를 **드물게** 쓰라고 한다([비자원 엔드포인트](#nonresource-endpoint)).
- **비교(해석)**
  | 방식 | 장점 | 단점 |
  |---|---|---|
  | `PATCH /orders/7 {"status":"cancelled"}` | 순수 자원 중심 | 가능한 전이 규칙을 클라이언트가 알아야 함, 부수 효과(환불 등)가 가려짐 |
  | `POST /orders/7/cancel` | 의도가 분명, 전이별로 권한·검증·부수 효과 처리 | URI에 동사가 들어감 |
  | 상태 변경 자원 생성 `POST /orders/7/cancellations` | 명사 유지, 취소 기록이 자원이 됨 | 설계가 한 단계 복잡 |
- **Fowler의 Level 2/3 관점**: 상태 코드와 동사를 정확히 쓰고(성공은 2xx, 충돌은 `409`), 가능한 전이를 **링크로 알려 주면(HATEOAS)** 클라이언트가 현재 상태에서 할 수 있는 동작만 보게 할 수 있다. 예: 취소 가능한 주문 응답에만 `cancel` 링크를 포함한다([상태에 맞는 링크](#links-by-resource-state)).
- **에이전트·도구 설계에서(해석)**: 에이전트에게는 "상태 필드를 고치는 도구"보다 "주문 취소" 같은 **의도가 드러나는 도구**가 안전하고 이해하기 쉽다. 상태 전이는 되돌릴 수 없는 경우가 많아 승인 단계와 멱등성([멱등성과 재시도](#idempotency-and-retries))이 중요하다.

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> 접수
  접수 --> 결제완료: POST /orders/7/pay
  결제완료 --> 발송: POST /orders/7/ship
  접수 --> 취소: POST /orders/7/cancel
  결제완료 --> 취소: POST /orders/7/cancel
```
```mermaid
flowchart LR
  A["PATCH status 직접 변경"] --- B["POST .../cancel 의도 명령"] --- C["POST .../cancellations 기록 자원"]
```

## 예시
```http
POST /orders/7/cancel
→ 200 OK  {"status":"cancelled","links":[]}
POST /orders/7/cancel   (이미 발송됨)
→ 409 Conflict
```
- 교육 소재: 자판기에서 "상태를 직접 바꾸지 말고 버튼(전이)을 누르게" 하는 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 상태 전이 하위 동작 | 전이별 명령 주소 |
| PATCH로 상태 변경 | 자원의 필드를 직접 수정 |
| [RPC 스타일](#rpc-style-vs-rest) | 동작 이름이 URI·메서드에 드러나는 설계 전반 |
| [비자원 엔드포인트](#nonresource-endpoint) | 자원에 속하지 않는 계산·변환 주소 |

## 더 읽을거리
- [Web API Design Best Practices (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — PATCH·상태 코드, 명사 URI 원칙(직접 읽음).
- [Richardson Maturity Model (Martin Fowler)](https://martinfowler.com/articles/richardsonMaturityModel.html) — 상태 코드와 링크(직접 읽음).
