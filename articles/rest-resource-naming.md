# 자원 URL 이름 짓기

> REST API에서 주소(URL)를 "무엇(명사)"으로 짓고 "무엇을 하는지(동사)"는 HTTP 메서드에 맡기는 이름 짓기 규칙. 예: `/orders` (O), `/create-order` (X).

## 쉽게 말하면
도서관 서가 번호는 "소설 서가 5번"처럼 **물건의 위치**를 가리킨다. "소설 빌려가기 5번"처럼 행동을 주소에 넣지 않는다. 빌리기·반납하기·검색하기는 사서에게 하는 요청(HTTP 메서드)이고, 주소는 책이 있는 곳(명사)만 말한다.

## 자세히
(Microsoft Azure Architecture Center "Web API design best practices", 직접 확인 2026-12. 특정 회사의 권고이며 표준이 하나로 정해진 것은 아니다.)
- **자원 중심**: RESTful 웹 API는 **자원(resource)** 중심으로 설계한다. 자원 URI는 업무 개체에 대응시키고, 가능하면 **명사**(자원)에 기반하고 동사(자원에 대한 작업)는 피한다.
- **명사를 쓴다**: `/orders`를 쓰고 `/create-order`는 쓰지 않는다. GET·POST·PUT·PATCH·DELETE가 이미 동사를 의미한다.
- **컬렉션은 복수 명사**: `/customers`는 고객 컬렉션, `/customers/5`는 ID 5인 고객. 컬렉션·항목을 계층으로 정리하면 직관적이고, 프레임워크가 `/customers/{id}` 같은 경로 매개변수로 라우팅하기 쉽다.
- **메서드와 주소의 조합(문서 표)**:
  | URI | POST | GET | PUT | DELETE |
  |---|---|---|---|---|
  | /customers | 고객 생성 | 모든 고객 조회 | 고객 일괄 갱신 | 모든 고객 삭제 |
  | /customers/1 | 오류 | 고객 1 상세 | 고객 1 갱신 | 고객 1 삭제 |
  | /customers/1/orders | 고객 1의 주문 생성 | 고객 1의 모든 주문 | 일괄 갱신 | 모두 삭제 |
- **관계는 단순하게**: `/customers/5/orders`처럼 연관을 표현할 수 있지만 `/customers/1/orders/99/products`처럼 여러 단계로 깊어지면 유지가 어렵고 관계가 바뀌면 경직된다. **팁: 컬렉션/항목/컬렉션보다 복잡한 URI를 요구하지 않는다.** 대신 응답 본문에 관련 자원 링크를 넣는다(HATEOAS).
- **너무 작은 자원을 많이 만들지 않는다**: 요청이 많은 "수다스러운(chatty) API"가 된다. 관련 정보를 묶어 한 번에 받게 하되, 불필요한 데이터까지 받아 지연이 늘지 않게 균형을 맞춘다.
- **버전**: 문서는 URI에 버전(`/v2/customers/3`)이나 쿼리 문자열(`?version=2`)로 구분하는 방법을 소개한다.
- **AI와 함께 쓸 때(이 지도의 제안)**: AI에게 API를 설계시키면 `/getUsers`, `/deleteUser` 같은 동사형 주소가 섞여 나오는 일이 많다. "복수 명사 + HTTP 메서드" 규칙을 지시문에 적고, 생성된 라우트 목록을 표로 뽑아 검토한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["GET /customers"] --> A1["목록"]
  B["GET /customers/5"] --> B1["5번 고객"]
  C["POST /customers"] --> C1["새 고객 생성"]
  D["DELETE /customers/5"] --> D1["5번 삭제"]
```
```mermaid
flowchart TD
  X["/getUsers /deleteUser: 동사 주소"] --> X1["메서드가 중복·일관성 없음"]
  Y["/users + GET/DELETE"] --> Y1["일관된 규칙"]
```

## 예시
메모 앱 API: `GET /notes`(목록), `POST /notes`(생성), `GET /notes/42`(상세), `PUT /notes/42`(수정), `DELETE /notes/42`(삭제), `GET /users/7/notes`(사용자 7의 메모). 보관 처리 같은 특수 동작은 `POST /notes/42/archive`처럼 하위 자원으로 표현하거나 `PATCH`로 상태 필드를 바꾼다(설계 예시, 후자는 흔한 관행).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자원(명사) 중심 URL | REST 권고, 메서드가 동작을 표현 |
| 동사형 URL(RPC 스타일) | `/doSomething`, 간단하지만 일관성이 낮음 |
| 쿼리 문자열 | 필터·정렬·버전 같은 조건 |
| [JSON 스키마](#json-schema) | 요청·응답 본문의 구조 규칙 |

## 더 읽을거리
- [Web API design best practices (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — 명사·복수·관계·표(직접 확인).
