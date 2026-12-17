# MCP 전송: stdio·Streamable HTTP

> MCP의 **전송(transport)** 은 JSON-RPC 메시지를 어떻게 실어 나를지 정하는 계층이다. 표준은 **stdio**(내 컴퓨터의 서브프로세스)와 **Streamable HTTP**(원격 서버) 두 가지이고, 메시지의 의미는 어느 쪽이든 같다.

## 쉽게 말하면
같은 편지(메시지)를 사내 인편(stdio)으로 보낼지, 우체국 창구(HTTP)로 보낼지의 차이다. 편지 내용과 쓰는 법은 같고 운반 방법만 다르다.

## 자세히
(MCP 공식 명세 2026-07-28판, 직접 읽음. 이전 판과 달라진 점이 크다)
- **공통**: 메시지는 UTF-8 JSON-RPC([JSON-RPC 2.0](#json-rpc)). 전송은 "바인딩"일 뿐 의미를 바꾸지 않는다. 클라이언트는 요청·알림을 보내고 서버는 응답·알림을 보낸다 — **서버가 클라이언트에 요청을 직접 보내지 않는다.** 서버가 입력이 필요하면 결과에 `InputRequiredResult`를 담아 돌려주고 클라이언트가 입력을 붙여 재요청한다(MRTR).
- **stdio**: 클라이언트가 서버를 **자식 프로세스**로 띄우고 `stdin`/`stdout`으로 통신. 메시지는 **줄바꿈으로 구분**되며 메시지 안에 줄바꿈이 없어야 한다. 서버는 `stdout`에 유효한 MCP 메시지만 쓰고, 로그는 `stderr`에 쓴다(클라이언트는 stderr를 오류로 단정하지 않는다). 종료는 stdin을 닫고 기다린 뒤 안 끝나면 강제 종료. 서버가 죽으면 재시작하고 진행 중이던 요청은 재시도한다. 요청 취소는 `notifications/cancelled`. 메타데이터는 본문(`_meta`)에만 있고 헤더 계층이 없다.
- **Streamable HTTP**: 서버는 **MCP 엔드포인트 하나**(예: `https://example.com/mcp`)를 제공하고, 클라이언트는 **모든 메시지를 별도의 HTTP POST**로 보낸다. `Accept`에 `application/json`과 `text/event-stream`을 모두 적고, 서버는 요청마다 **JSON 한 덩어리** 또는 **요청 범위의 SSE 스트림**(진행 알림 후 최종 응답)으로 답한다. 알림 POST는 `202 Accepted`. 요청 취소는 SSE 스트림을 닫는 것.
  - 매 요청에 `MCP-Protocol-Version`(예: `2026-07-28`), `Mcp-Method`, `Mcp-Name`(도구 호출 등) 헤더를 넣어 게이트웨이가 본문을 열지 않고도 라우팅하게 한다. 헤더와 본문이 다르면 `400`과 `-32020 HeaderMismatch`.
  - 서버 변경 알림(도구 목록 변경 등)은 `subscriptions/listen` 요청의 장기 SSE 스트림으로 받는다.
- **2026-07-28 개정의 변화**: GET 스트림 엔드포인트와 **프로토콜 수준 세션이 제거**되었다. 이전 판(2025-03-26~2025-11-25)은 `Mcp-Session-Id`·GET 스트림·`Last-Event-ID` 재개를 썼고, 구 HTTP+SSE(2024-11-05)는 **폐기(deprecated)** 상태다. 오래된 클라이언트와 호환하려면 `server/discover` 등으로 서버 시대를 판별하고 `initialize` 방식으로 후퇴하는 절차를 따른다.
- **보안(명세 필수)**: HTTP 서버는 DNS 리바인딩 방어를 위해 `Origin` 헤더를 검증(잘못되면 403), 로컬 실행 시 `127.0.0.1`에만 바인딩, 모든 연결에 인증을 구현.
- **선택 기준(해석)**: 개인 PC의 파일·로컬 도구는 stdio(설정 쉬움, 네트워크 없음). 팀 공용·SaaS·원격은 Streamable HTTP(인증·확장성). 이 지도의 다른 글에서 말한 프로토콜 버전은 날짜별로 달라지니 사용 SDK가 지원하는 버전을 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    C1["클라이언트"] -->|"stdin/stdout<br/>줄바꿈 구분 JSON-RPC"| S1["로컬 서버<br/>자식 프로세스"]
    C2["클라이언트"] -->|"HTTP POST 요청마다"| S2["원격 서버<br/>/mcp 엔드포인트"]
    S2 -->|"JSON 또는 SSE 스트림"| C2
```
```mermaid
sequenceDiagram
    participant 클라이언트
    participant 서버
    클라이언트->>서버: POST tools/call (+ MCP-Protocol-Version, Mcp-Method)
    서버-->>클라이언트: SSE 진행 알림
    서버-->>클라이언트: 최종 응답, 스트림 종료
```

## 예시
- Claude Code에서 로컬 파일 서버를 `npx ...`로 등록하면 stdio. 사내 SaaS의 MCP 주소 `https://.../mcp`를 등록하면 Streamable HTTP.
- 교육 포인트: "프로토콜은 같고 배달 방식만 다르다"를 우편 비유로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| stdio | 로컬 서브프로세스, 줄바꿈 JSON-RPC, 헤더 없음 |
| Streamable HTTP | POST 한 건씩, JSON 또는 SSE 응답, 헤더 미러링 |
| HTTP+SSE(2024-11-05) | 폐기된 옛 방식 |
| [MCP](#mcp) | 프로토콜 전체 |

## 더 읽을거리
- [MCP 명세: Transports](https://modelcontextprotocol.io/specification/latest/basic/transports) — 전송 개요(직접 읽음).
- [MCP 명세: Streamable HTTP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) — 헤더·세션 제거·보안(직접 읽음).
- [MCP 명세: stdio (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) — 프레이밍·종료(직접 읽음).
