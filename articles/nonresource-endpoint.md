# 비자원 엔드포인트

> REST는 "자원(명사)을 URI로, 동작은 HTTP 동사로" 설계하지만, **계산·변환처럼 자원에 딱 맞지 않는 동작**도 있다. 이런 경우 함수를 호출해 결과를 돌려주는 **의사(pseudo) 자원 엔드포인트**(예: `/add?operand1=99&operand2=1`)를 아껴서 쓰는 방식이 허용된다.

## 쉽게 말하면
도서관 목록(자원)에는 "책 대출" 같은 일이 잘 맞지만, "계산대에서 환율 계산해 줘" 같은 일은 책이 아니라 서비스 창구에 가서 묻는 일이다. 이런 창구는 자원 목록이 아닌 별도 창구로 두되 많이 만들지 않는다.

## 자세히
(Microsoft Azure Architecture Center "Web API Design Best Practices"를 2026-12-14에 읽었다.)
- **기본 원칙(문서)**: REST API는 **자원 중심**이다. 가능하면 자원 URI는 **명사**에 기반하고 동사에 기반하지 않는다. 예: `/orders`는 좋고 `/create-order`는 피한다. GET·POST·PUT·PATCH·DELETE가 이미 동작을 나타내기 때문이다. 컬렉션은 **복수 명사**, URI 구조는 *collection/item/collection*보다 복잡하지 않게 한다.
- **예외(문서의 Tip)**: 웹 API가 구현하는 모든 연산을 특정 자원에 대응시킬 수는 없을 수 있다. 이런 **비자원(nonresource) 시나리오**는 함수를 호출하고 결과를 HTTP 응답으로 돌려주는 요청으로 처리할 수 있다. 예: 계산기 API가 덧셈·뺄셈을 의사 자원으로 노출하고 질의 문자열로 인자를 전달한다. `GET /add?operand1=99&operand2=1`은 본문에 `100`을 담아 응답한다. 그러나 문서는 "이런 형태의 URI는 **드물게** 사용해야 한다"고 한다.
- **판단 기준(해석)**
  | 동작 | 권장 |
  |---|---|
  | 주문 생성·조회·수정·삭제 | 자원 + 동사(`POST /orders`) |
  | 상태 전환(취소 등) | 자원의 하위 동작이나 상태 변경([상태 전이 하위 동작](#state-transition-subresource)) |
  | 순수 계산·변환·검증(부작용 없음) | 비자원 엔드포인트(`GET /convert?...`)도 가능 |
  | 부작용이 있는 명령 | 안전하지 않은 동사(POST)로. GET에 숨기지 않는다 |
- **AI 도구 설계와의 연결(해석)**: LLM 에이전트의 도구는 본질적으로 "함수 호출"이라 비자원 엔드포인트와 닮았다. 자원 중심 REST를 에이전트에 그대로 노출하면 호출 수가 늘어 비효율적일 수 있어 **의도 단위 도구**로 감싸는 접근이 쓰인다([의도 단위 에이전트 도구](#intent-level-agent-tools)).
- **주의**: 부작용이 있는 동작을 GET으로 두면 캐시·크롤러·미리보기가 실행해 사고가 난다.

## 그림으로 보기
```mermaid
flowchart TD
  Op["필요한 동작"] --> Q{"자원에 대응되나?"}
  Q -- "예" --> R["명사 URI + HTTP 동사"]
  Q -- "아니오: 계산·변환" --> N["비자원 엔드포인트 (드물게)"]
```
```mermaid
flowchart LR
  G["GET /add?operand1=99&operand2=1"] --> Res["200 · 100"]
```

## 예시
```http
GET /add?operand1=99&operand2=1
→ 200 OK
100
```
- 교육 소재: "모든 것을 자원으로 만들 수는 없다"는 설계의 현실성과 "예외는 드물게"라는 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자원 엔드포인트 | 명사 URI + 동사. REST의 기본 |
| 비자원 엔드포인트 | 함수 호출형 URI. 예외적 사용 |
| [RPC 스타일](#rpc-style-vs-rest) | 동작 이름 중심 설계 전반 |
| [리처드슨 모델](#richardson-maturity-model) | 자원·동사·링크의 성숙도 |

## 더 읽을거리
- [Web API Design Best Practices (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — 명사 URI와 비자원 시나리오 Tip(직접 읽음).
