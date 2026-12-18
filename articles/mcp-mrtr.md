# MRTR(다중 왕복 요청)

> **Multi Round-Trip Requests.** MCP 서버가 도구를 실행하다 **사용자 입력·LLM 응답·작업 폴더 정보가 필요해졌을 때**, 직접 클라이언트에 요청을 보내는 대신 `InputRequiredResult`로 "이게 필요하다"고 **되묻고**, 클라이언트가 답을 채워 **원래 요청을 다시 보내는** 방식이다(SEP-2322). 2026-07-28 개정에서 서버→클라이언트 요청 방식을 대체했다.

## 쉽게 말하면
관공서 민원 창구에서 "서류가 하나 부족합니다. 이것을 가져오세요"라고 **반려 쪽지**를 주면, 민원인이 서류를 챙겨 **원래 신청서에 붙여 다시 제출**하는 흐름이다. 창구 직원이 민원인 집에 전화를 걸어 따로 물어보는(서버가 클라이언트에 요청) 방식이 아니라서, 창구는 어느 직원이든 상관없이 처리할 수 있다.

## 자세히
(MCP 사양 draft "Streamable HTTP" 페이지를 2026-12-18에 직접 읽음. 세부 규칙은 MRTR 페이지·SEP-2322 확인 필요 — 이번에 열지 않음)
- **배경**: 이전 개정(2025-03-26~2025-11-25)에서는 서버가 SSE 스트림 위에 별도 JSON-RPC **요청**(샘플링·엘리시테이션·roots 조회)을 보낼 수 있었다. 새 개정에서는 서버가 독립 요청을 보내는 것이 **금지**된다(MUST NOT).
- **새 흐름(문서의 다이어그램)**
  1. 클라이언트가 `tools/call`(id 1)을 POST.
  2. 서버가 사용자 입력 또는 LLM 완성이 필요하다고 판단하고 **`InputRequiredResult`**(`inputRequests: elicitation/create` 등)를 응답.
  3. 클라이언트가 필요한 입력을 모은다.
  4. 클라이언트가 **같은 요청을 다시 POST**(id 2): 원래 파라미터 + **`inputResponses`**.
  5. 서버가 최종 결과를 반환.
- **무엇을 되물을 수 있나**: 샘플링(LLM 완성 요청), 엘리시테이션(사용자에게 정보 입력 요청), roots(작업 폴더 목록). 이들이 이제 "결과 안의 입력 요청"으로 표현된다.
- **왜 좋은가(해석)**: 모든 요청이 독립적으로 완결되므로 [무상태 서버](#mcp-stateless-2026)·로드밸런서와 잘 맞는다. 서버가 열린 연결을 붙잡고 클라이언트의 대답을 기다릴 필요가 없다.
- **함께 알아 둘 것**: 일반 알림(`notifications/progress` 등)은 여전히 해당 요청의 응답 스트림에서 올 수 있고, 장기 변경 알림은 `subscriptions/listen` 스트림으로 간다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant S as 서버
    C->>S: POST tools/call (id 1)
    S-->>C: InputRequiredResult (inputRequests: elicitation/create)
    Note over C: 사용자에게 물어 입력 수집
    C->>S: POST tools/call (id 2) + inputResponses
    S-->>C: 최종 결과
```
```mermaid
flowchart LR
    O["이전: 서버가 SSE 위에<br/>독립 요청 전송"] --> N["현재: 결과 안의 inputRequests로 되묻고<br/>클라이언트가 재요청"]
```

## 예시
- "배포 도구"가 실행 중 "프로덕션에 배포할까요? (예/아니오)"가 필요하면 `elicitation/create`를 담은 `InputRequiredResult`를 반환 → 클라이언트가 사용자에게 확인을 받고 답을 붙여 재요청.
- 서버가 요약을 위해 LLM 완성이 필요하면 샘플링 요청을 결과에 담아 클라이언트의 모델이 대신 생성하게 한다.
- 교육 포인트: "시스템이 사람에게 승인을 구하는 지점(human-in-the-loop)을 프로토콜이 어떻게 표현하나"의 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MRTR | 되묻기를 결과로 반환 + 클라이언트 재요청 |
| 서버 발신 요청(이전) | 서버가 열린 스트림으로 직접 요청(제거됨) |
| [엘리시테이션](#mcp-elicitation) | 사용자에게 정보를 묻는 기능 자체 |
| [JSON-RPC 알림](#jsonrpc-notification) | 응답을 기대하지 않는 단방향 메시지 |

## 더 읽을거리
- [MCP 사양: Streamable HTTP (draft)](https://modelcontextprotocol.io/specification/draft/basic/transports/streamable-http.md) — MRTR 흐름도와 "서버는 독립 요청을 보내면 안 된다" 규칙을 확인.
