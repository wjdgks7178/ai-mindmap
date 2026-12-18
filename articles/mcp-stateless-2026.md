# MCP 2026-07-28: 세션 제거

> MCP 사양의 **2026-07-28 개정**에서 Streamable HTTP는 **프로토콜 수준의 세션(`Mcp-Session-Id`)과 GET 스트림 엔드포인트를 없앴다.** 모든 요청이 스스로 프로토콜 버전·클라이언트 정보를 `_meta`에 싣는 **무상태(stateless)** 구조가 되어, 로드밸런서 뒤에서 서버를 늘리기 쉬워졌다.

## 쉽게 말하면
예전 방식은 은행 창구에서 "저 아까 번호표 17번인데요"라며 앞선 대화를 이어 가는 것이었다. 그러려면 같은 창구 직원이 계속 응대해야 한다. 새 방식은 **매번 신청서에 내 정보를 전부 적어서 낸다.** 어느 창구에서 받아도 처리할 수 있어 줄이 길어도 창구를 늘리면 된다.

## 자세히
(MCP 사양 draft의 "Streamable HTTP"와 "Transports" 페이지를 2026-12-18에 직접 읽음. 아직 초안 문서이므로 최종본과 다를 수 있다)
- **무엇이 바뀌었나(문서의 노트)**: 개정 2026-07-28에서 ① **GET 스트림 엔드포인트 제거** ② **프로토콜 수준 세션 제거**. 호환성은 클라이언트가 직접 신경 써야 한다.
- **이전 방식(2025-03-26~2025-11-25)**: 서버가 `Mcp-Session-Id` 헤더로 세션을 발급하고(HTTP DELETE로 종료), 클라이언트가 HTTP GET으로 독립 SSE 스트림을 열어 서버 발신 메시지를 받고, 서버가 SSE 위에 JSON-RPC **요청**을 보내고, `Last-Event-ID`로 스트림을 재개할 수 있었다. **이 모두가 새 개정에서는 빠졌다.**
- **새 구조**: ① 서버는 POST를 받는 **단일 MCP 엔드포인트**만 제공 ② 클라이언트는 모든 JSON-RPC 요청·알림을 **각각의 HTTP POST**로 보냄 ③ 서버는 JSON 한 개 또는 **요청 범위의 SSE 스트림**으로 응답 ④ **모든 요청이 `_meta.io.modelcontextprotocol/*`에 프로토콜 버전·클라이언트 능력**을 포함(초기화 `initialize` 핸드셰이크 대신) ⑤ 오래 유지되는 변경 알림은 `subscriptions/listen` 요청의 응답 스트림으로 ⑥ 서버가 클라이언트에 뭔가 필요할 땐 [MRTR](#mcp-mrtr).
- **구버전 클라이언트를 만난 서버(문서의 권고)**: GET·DELETE에는 `405 Method Not Allowed`, `Mcp-Session-Id`는 **무시**(발급·반향 금지), `Last-Event-ID`도 무시(스트림 재개 불가).
- **이점(해석)**: 서버가 요청 사이에 상태를 기억할 필요가 없어 어느 인스턴스가 받아도 되므로 수평 확장·서버리스 배포가 쉬워진다. 대신 클라이언트가 매 요청에 메타데이터를 싣는다.
- **하위 호환**: 모던 요청을 먼저 시도하고 `400`이면 본문이 모던 오류인지 확인해 `initialize` 방식으로 폴백하는 절차가 사양에 있다.

## 그림으로 보기
```mermaid
flowchart LR
    subgraph O["이전 2025-11-25까지"]
        o1["initialize 핸드셰이크"] --> o2["Mcp-Session-Id 발급"] --> o3["GET 스트림으로 서버 메시지"]
    end
    subgraph N["2026-07-28"]
        n1["요청마다 _meta에 버전·능력"] --> n2["세션 없음"] --> n3["어느 서버 인스턴스든 처리"]
    end
```
```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버(상태 없음)
    C->>S: POST tools/call (_meta: 버전·클라이언트 정보)
    S-->>C: JSON 응답 또는 SSE 스트림
    C->>S: POST subscriptions/listen
    S-->>C: 열린 SSE로 변경 알림
```

## 예시
- 로드밸런서 뒤 서버 5대로 MCP 서버를 운영할 때, 이전엔 세션 고정(sticky session)이 필요했지만 새 개정에서는 요청마다 어느 서버로 가도 된다(구조상의 이점, 해석).
- 교육 포인트: "상태를 서버가 기억하지 않는다 = 무상태"는 웹 확장성의 기본 개념. HTTP 쿠키·세션과 비교해 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프로토콜 세션(이전) | 서버가 연결 상태를 기억, `Mcp-Session-Id` |
| 무상태(2026-07-28) | 요청마다 필요한 정보를 모두 싣고 서버는 기억 안 함 |
| [MCP 전송](#mcp-transport) | stdio·Streamable HTTP 등 운반 방식 전체 |
| [SSE](#sse-server-sent-events) | 서버가 응답을 스트림으로 흘리는 방식(요청 범위로 한정됨) |

## 더 읽을거리
- [MCP 사양: Streamable HTTP (draft)](https://modelcontextprotocol.io/specification/draft/basic/transports/streamable-http.md) — 개정 2026-07-28 변경 노트, 이전 개정과의 호환 절을 확인.
- [MCP 사양: Transports (draft)](https://modelcontextprotocol.io/specification/draft/basic/transports) — 전송을 "바인딩"으로 보는 구조와 요청 메타데이터를 확인.
