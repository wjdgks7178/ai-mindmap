# JSON-RPC 알림(notification)

> JSON-RPC 2.0에서 **`id` 필드가 없는 요청**을 알림이라 한다. 서버는 알림에 **응답해서는 안 된다**. "보내고 잊기(fire-and-forget)" 방식의 메시지이며 MCP에서는 진행률·목록 변경 같은 단방향 소식에 쓰인다.

## 쉽게 말하면
전화는 상대가 "여보세요"하고 받아야 통화가 된다(요청-응답). 알림은 우편함에 넣는 **통지문**이다. 보낸 사람은 읽었는지 알 수 없고, 받은 사람도 답장할 필요가 없다. 잘못 보내도 "주소가 틀렸다"는 연락을 받을 방법이 없다.

## 자세히
(JSON-RPC 2.0 사양 jsonrpc.org를 2026-12-18에 직접 읽음)
- **정의**: "A Notification is a Request object without an 'id' member." 서버는 알림에 대해 응답하지 **않아야 한다**. 배치 안의 알림도 같다.
- **오류를 알 수 없다**: 응답이 없으므로 클라이언트는 알림의 실패를 알 방법이 없다.
- **요청 객체**: `jsonrpc`(정확히 `"2.0"`), `method`(문자열, `rpc.`로 시작하는 이름은 예약), `params`(선택, 배열 또는 객체), `id`(선택: 문자열·숫자·null. **생략하면 알림**).
- **응답 객체**: `jsonrpc`, `result`(성공 시) 또는 `error`(실패 시) — **둘 중 정확히 하나**, 그리고 요청과 같은 `id`(파싱 오류 등으로 모르면 null).
- **오류 코드**: -32700 Parse error, -32600 Invalid Request, -32601 Method not found, -32602 Invalid params, -32603 Internal error, -32000~-32099는 구현 정의 서버 오류.
- **배치**: 요청 배열을 보내면 응답 배열이 순서와 무관하게 오되, **알림의 응답은 없다.** 배치가 전부 알림이면 서버는 **아무것도 반환하지 않는다.** 빈 배열·잘못된 배치는 단일 오류 응답.
- **MCP와의 관계**: MCP는 JSON-RPC로 메시지를 인코딩한다. 예컨대 `notifications/progress`·`notifications/message`는 알림이다. Streamable HTTP에서 클라이언트가 알림을 POST하면 서버가 받아들일 때 **HTTP 202 Accepted(본문 없음)**로 답하는데, 이는 HTTP 층의 확인일 뿐 JSON-RPC 응답이 아니다(사양 초안 기준).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버
    C->>S: 요청 {id:1, method:"tools/call"}
    S-->>C: 응답 {id:1, result:...}
    C->>S: 알림 {method:"notifications/x"} (id 없음)
    Note over S: 응답하지 않음
```
```mermaid
flowchart TD
    M["JSON-RPC 메시지"] --> Q{"id 필드가 있나?"}
    Q -->|"있음"| R["요청: 응답 필요"]
    Q -->|"없음"| N["알림: 응답 금지"]
```

## 예시
```json
{"jsonrpc": "2.0", "method": "notifications/progress", "params": {"progress": 30}}
```
- 긴 작업의 진행률 30%를 서버가 알림으로 흘려보낸다.
- 알림 안에서 실패가 나도 알려 줄 방법이 없으므로, 중요한 명령은 알림이 아니라 요청으로 보낸다.
- 교육 포인트: "응답이 필요한 메시지와 필요 없는 메시지를 구분한다"는 시스템 설계의 기본기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 요청 | `id` 있음, 응답 필수 |
| 알림 | `id` 없음, 응답 금지 |
| HTTP 202 | 알림을 서버가 받았다는 HTTP 층 확인(JSON-RPC 응답 아님) |
| [JSON-RPC](#json-rpc) | 이 규약 전체 |

## 더 읽을거리
- [JSON-RPC 2.0 사양](https://www.jsonrpc.org/specification) — 알림 정의, 요청·응답·오류 객체, 배치 규칙을 확인.
