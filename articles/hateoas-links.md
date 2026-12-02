# HATEOAS 링크

> API 응답 안에 "다음에 이동할 수 있는 관련 자원과 가능한 동작의 링크"를 함께 담아, 클라이언트가 URI 규칙을 미리 알지 못해도 링크를 따라가며 사용할 수 있게 하는 REST 원칙(Hypertext As The Engine Of Application State).

## 쉽게 말하면
웹 사이트는 주소를 외우지 않아도 화면의 링크를 눌러 이동한다. HATEOAS는 API도 그렇게 "다음에 갈 수 있는 곳"을 응답에 적어 주자는 것이다. 지도 대신 이정표가 길마다 세워진 도로와 같다.

## 자세히
(Microsoft Azure Architecture Center "Web API design best practices"의 HATEOAS·성숙도 모델 절 직접 확인 2026-12.)
- **원칙(문서)**: REST를 쓰는 주요 이유는 URI 체계를 미리 몰라도 전체 자원을 탐색할 수 있다는 점이다. 각 GET 응답은 요청된 객체와 직접 관련된 자원을 찾을 링크를 담고, 각 자원에서 가능한 동작도 알려 줘야 한다. 시스템이 유한 상태 기계처럼 동작하고 응답이 다음 상태로 가는 정보를 담는다.
- **표준 부재(문서)**: HATEOAS를 모델링하는 범용 표준은 없고 문서의 예시는 하나의 독자적 방식이다.
- **응답 예(문서 요약)**: 주문 3의 응답에 `links` 배열이 있고 각 항목이 관계(`rel`: customer, self), URI(`href`), HTTP 메서드(`action`), 지원 MIME 형식(`types`)을 담는다. 클라이언트는 이 정보로 동작을 호출한다. `self` 링크는 받은 자원 자신을 가리킨다. 링크 집합은 **자원의 상태에 따라 달라질 수** 있다(예: 이미 취소된 주문엔 취소 링크가 없음).
- **자원 URI 관계와의 연결(같은 문서)**: `/customers/5/orders`처럼 관계를 URI로 표현할 수 있지만 너무 확장하면 구현이 번거로우니 응답 본문의 링크로 관련 자원에 접근하게 하는 편이 낫다고 한다.
- **리처드슨 성숙도 모델(2008, 문서 소개)**: Level 0 하나의 URI에 모든 동작을 POST(SOAP류), Level 1 자원별 URI, Level 2 HTTP 메서드로 동작 표현(실제 공개 API 다수가 이 수준), **Level 3 하이퍼미디어(HATEOAS)**. 문서는 Fielding의 정의상 Level 3이 진정한 RESTful API라고 설명한다.
- **버전 관리와의 상호작용(문서)**: URI·쿼리·헤더 버전 방식은 링크에 버전 정보를 넣어야 해서 HATEOAS 구현이 복잡해지고, 미디어 타입 버전 방식은 링크에 관련 MIME 타입을 넣기 좋아 HATEOAS와 잘 맞는다고 한다([API 버전 표기](#api-versioning-uri-query)).
- **현실(이 지도의 정리)**: 많은 API가 Level 2에 머무는 이유는 링크 설계·클라이언트 구현 비용 때문이다. 다만 페이지 이동 링크(`next`, `prev`)처럼 일부만 도입하는 방법이 흔하다. 에이전트가 API를 탐색할 때 링크가 있으면 문서 없이도 다음 행동을 고르기 쉬워진다(해석).

## 그림으로 보기
```mermaid
flowchart LR
  A["GET /orders/3"] --> R["응답: 주문 정보 + links"]
  R --> L1["rel=customer GET /customers/3"]
  R --> L2["rel=self PUT /orders/3"]
  R --> L3["rel=self DELETE /orders/3"]
```
```mermaid
flowchart TD
  L0["Level 0: 한 URI, POST만"] --> L1["Level 1: 자원별 URI"]
  L1 --> L2["Level 2: HTTP 메서드 활용"]
  L2 --> L3["Level 3: HATEOAS 링크"]
```

## 예시
주문 응답에 `{"rel":"cancel","href":"/orders/3/cancel","action":"POST"}` 링크가 있을 때만 UI가 "취소" 버튼을 보여 준다. 배송이 시작되면 서버가 이 링크를 빼서 클라이언트가 취소할 수 없다는 것을 코드 수정 없이 알게 된다(링크가 상태에 따라 바뀐다는 문서 설명을 응용한 가상 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HATEOAS | 응답에 가능한 동작·관련 링크 포함 |
| 문서화(OpenAPI) | 개발 시점에 보는 설명서 |
| 페이지네이션 링크 | HATEOAS의 가장 흔한 부분 적용 |
| [RPC 스타일](#rpc-style-vs-rest) | 동사형 주소로 동작을 직접 호출 |

## 더 읽을거리
- [Web API design best practices (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — HATEOAS와 성숙도 모델(해당 절 확인).
