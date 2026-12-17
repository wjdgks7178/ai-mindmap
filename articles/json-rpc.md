# JSON-RPC 2.0

> 원격 함수 호출을 **JSON 메시지**로 주고받는 아주 작은 규약. MCP는 모든 메시지를 이 형식으로 쓴다.

## 쉽게 말하면
식당 주문서 양식이다. "주문 번호(id), 메뉴(method), 옵션(params)"를 적어 내면 주방이 같은 번호를 붙여 "결과" 또는 "못 만드는 이유"를 돌려준다. 번호가 없는 쪽지(알림)는 답을 기대하지 않는다.

## 자세히
(JSON-RPC 2.0 명세 직접 읽음)
- **요청(Request)**: `jsonrpc: "2.0"`, `method`(호출할 이름), `params`(선택, 배열 또는 객체), `id`(문자열·숫자, 클라이언트가 정함).
- **응답(Response)**: `jsonrpc`, `id`(요청과 같은 값), 그리고 `result`(성공)와 `error`(실패) 중 **하나만**.
- **알림(Notification)**: `id`가 **없는** 요청. 서버는 응답하면 안 된다 — 성공·실패를 알 수 없다.
- **오류 객체**: `code`(정수), `message`(한 문장), `data`(선택). 표준 코드: `-32700` Parse error, `-32600` Invalid Request, `-32601` Method not found, `-32602` Invalid params, `-32603` Internal error, `-32000~-32099` 서버 정의.
- **배치**: 요청 객체의 배열을 보내면 응답 배열을 돌려준다(순서 무관). 알림만 있는 배치는 응답이 없다. (MCP 2026-07-28판의 Streamable HTTP는 본문에 요청 한 건씩을 POST한다.)
- **MCP에서의 모양**
  ```json
  {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_weather","arguments":{"location":"Seattle, WA"}}}
  ```
  응답은 같은 `id`를 달고 `result`를 담는다. MCP는 이 위에 `_meta`로 프로토콜 버전·클라이언트 정보를 얹고, 헤더 불일치 `-32020` 같은 자체 오류 코드를 정의한다(MCP 명세 확인).
- **왜 쓰나**: 단순하고 언어 중립적이며 전송(stdio, HTTP)과 분리돼 있다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant 클라이언트
    participant 서버
    클라이언트->>서버: {"id":1,"method":"tools/call","params":{...}}
    서버-->>클라이언트: {"id":1,"result":{...}}
    클라이언트->>서버: {"method":"notifications/cancelled"} (id 없음)
    Note over 서버: 알림은 응답하지 않음
```
```mermaid
flowchart TD
    R["응답"] --> S["result: 성공"]
    R --> E["error: code·message·data"]
    S -.->|"동시에 존재 금지"| E
```

## 예시
- 잘못된 메서드 호출 → `{"jsonrpc":"2.0","id":7,"error":{"code":-32601,"message":"Method not found"}}`.
- 교육 포인트: "AI 도구 연결 표준도 결국 JSON 쪽지 규칙"임을 눈으로 보여 주기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON-RPC | 메시지 형식(함수 호출 스타일) |
| REST | 자원(URL)과 HTTP 메서드 중심 |
| [MCP 전송](#mcp-transport) | 메시지를 실어 나르는 방법 |
| [함수 호출 스키마](#function-calling-schema) | 모델이 도구를 부르는 입력 형식 |

## 더 읽을거리
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification) — 원문(직접 읽음).
- [MCP 명세: Transports](https://modelcontextprotocol.io/specification/latest/basic/transports) — MCP의 사용(직접 읽음).
