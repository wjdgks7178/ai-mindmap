# SSE(Server-Sent Events)

> **서버가 HTTP 응답 하나를 닫지 않고 열어 둔 채 이벤트를 계속 흘려보내는** 단방향 스트리밍 기술. `Content-Type: text/event-stream`으로 응답하고, 클라이언트는 `EventSource` 같은 API로 받는다. ChatGPT식 "글자가 한 글자씩 나오는" 응답과 MCP·LLM API의 스트리밍이 이 형식을 쓴다.

## 쉽게 말하면
라디오 방송과 같다. 청취자(클라이언트)는 주파수를 맞춰 두기만 하고, 방송국(서버)이 말하고 싶을 때마다 내보낸다. 청취자가 방송국에 말을 걸 수는 없다(그건 별도로 전화=일반 요청을 해야 한다).

## 자세히
(MDN "Using server-sent events"를 2026-12-18에 직접 읽음)
- **단방향**: 서버 → 브라우저. 클라이언트가 이 연결로 이벤트를 되돌려 보낼 수는 없다.
- **응답 규칙**: `Content-Type: text/event-stream`, UTF-8, **빈 줄 하나(줄바꿈 두 번)**가 메시지의 끝.
- **메시지 필드**
  | 필드 | 의미 |
  |---|---|
  | `data` | 내용. `data:` 줄이 여러 개면 줄바꿈으로 이어 붙인다 |
  | `event` | 이벤트 이름. 없으면 기본 `message` 이벤트 |
  | `id` | `EventSource`의 마지막 이벤트 ID로 기록됨 |
  | `retry` | 재연결 대기 시간(밀리초 정수) |
  콜론(`:`)으로 시작하는 줄은 **주석**이며 keep-alive에 자주 쓴다. 알 수 없는 필드는 무시.
- **클라이언트(JS)**: `new EventSource("/sse-demo")` → `onmessage`(이름 없는 이벤트), `addEventListener("ping", …)`(이름 있는 이벤트), `onerror`, `close()`. 다른 출처에는 `{ withCredentials: true }`.
- **재연결**: 연결이 끊기면 브라우저가 **자동 재시도**한다. 서버는 `retry:`로 간격을, `id:`로 위치를 알려 줄 수 있다. 문서가 명시하진 않지만 HTML 표준에 따라 브라우저가 재연결 시 그 ID를 `Last-Event-ID` 헤더로 돌려보내므로 서버가 이어 보낼 수 있다(해석).
- **한계**: HTTP/1.1에서는 브라우저당 도메인당 **약 6개**의 SSE 연결만(모든 탭이 공유, Chrome·Firefox에서 "Won't fix"). HTTP/2는 훨씬 많다(기본 약 100 동시 스트림).
- **AI 서비스에서**: LLM API 스트리밍은 SSE 형식으로 `message_start`·`content_block_delta` 같은 이벤트를 흘린다([스트리밍](#streaming-responses)). MCP Streamable HTTP도 요청 범위의 SSE 스트림으로 응답할 수 있다([MCP 무상태](#mcp-stateless-2026)).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant C as 브라우저 EventSource
    participant S as 서버
    C->>S: GET /stream
    S-->>C: 200 text/event-stream (연결 유지)
    S-->>C: event: ping / data: {...} (빈 줄)
    S-->>C: data: 안녕 (빈 줄)
    Note over C,S: 끊기면 브라우저가 자동 재연결 (Last-Event-ID)
```
```mermaid
flowchart LR
    A["일반 HTTP<br/>요청 1 → 응답 1 → 종료"] --> B["SSE<br/>요청 1 → 응답 계속 흘림"]
    B --> C["WebSocket<br/>양방향"]
```

## 예시
```text
: keep-alive comment

event: ping
id: 1
data: {"time": "02:33:48"}

data: A system message
data: spanning two lines

```
- 위 두 번째 블록은 `message` 이벤트로 `"A system message\nspanning two lines"`가 전달된다.
- 챗봇 화면에서 답변이 타자 치듯 나오는 것은 LLM API가 SSE로 조각을 흘리고 화면이 이어 붙이기 때문.
- 교육 포인트: "스트리밍 = 응답을 끊지 않고 조금씩 보내기"를 라디오 방송 비유로.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SSE | 서버→클라이언트 단방향, HTTP 위, 자동 재연결 |
| WebSocket | 양방향, 별도 프로토콜 |
| 롱 폴링 | 요청을 반복해 응답을 늦게 받는 방식 |
| [스트리밍 응답](#streaming-responses) | LLM API가 SSE 등으로 조각을 보내는 응용 |

## 더 읽을거리
- [MDN: Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) — 메시지 형식, EventSource, 재연결, 연결 수 제한을 확인.
