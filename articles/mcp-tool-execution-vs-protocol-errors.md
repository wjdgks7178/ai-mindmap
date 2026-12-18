# 도구 실행 오류 vs 프로토콜 오류

> MCP 도구는 오류를 **두 가지 방식**으로 알린다. ① **프로토콜 오류**: 요청 구조 자체가 잘못됨(모르는 도구, 형식 오류, 서버 오류) → 표준 JSON-RPC `error`. ② **도구 실행 오류**: 호출은 정상인데 작업이 실패함(API 실패, 입력 검증 실패, 업무 규칙 위반) → 결과에 **`isError: true`**. 모델이 스스로 고쳐 다시 시도할 수 있는 것은 후자다.

## 쉽게 말하면
민원 창구에서 "이 서류 양식은 우리 창구 소관이 아닙니다"(프로토콜 오류: 신청 방식 자체가 틀림)와 "출생일이 미래로 적혀 있어요, 다시 써 주세요"(도구 실행 오류: 내용을 고치면 됨)의 차이다. 앞의 것은 민원인이 고치기 어렵지만 뒤의 것은 안내를 받고 바로 수정할 수 있다.

## 자세히
(MCP 사양 draft "Tools" 페이지의 Error Handling 절을 2026-12-18에 직접 읽음)
- **프로토콜 오류**: "모델이 고치기 어려운" 요청 구조 문제 — 알 수 없는 도구, `CallToolRequest` 스키마를 만족하지 못하는 잘못된 형식, 서버 오류. 표준 JSON-RPC 오류로 반환. 예: `{"error": {"code": -32602, "message": "Unknown tool: invalid_tool_name"}}`.
- **도구 실행 오류**: "언어 모델이 **자기 수정(self-correct)**하고 조정된 파라미터로 재시도할 수 있는 실행 가능한 피드백" — API 실패, 입력 검증 오류(날짜 형식·범위), 비즈니스 로직 오류. 결과에 `"isError": true`와 설명 텍스트를 담는다. 예: "출발일이 잘못됨: 미래여야 합니다. 현재 날짜는 08/08/2025."
- **클라이언트의 의무(권고)**: 도구 실행 오류는 모델에 **전달해야 한다(SHOULD)** — 자기 수정을 가능하게 한다. 프로토콜 오류는 전달해도 되지만(MAY) 복구 성공률이 낮다.
- **좋은 오류 메시지**: 무엇이 잘못됐고 어떻게 고칠지 구체적으로. "failed"보다 "날짜는 YYYY-MM-DD 형식, 오늘 이후여야 함".
- **보안 맥락(문서)**: 서버는 입력 검증·접근 통제·호출 속도 제한·출력 정제를 해야 하고, 클라이언트는 민감 작업의 사용자 확인·타임아웃·감사 로그를 갖춘다.
- **같은 철학의 비교(Claude API)**: Claude API의 `tool_result`에서도 도구 실패를 `is_error: true`로 돌려주면 Claude가 재시도하거나 설명한다([tool_use_id](#tool-use-id)).

## 그림으로 보기
```mermaid
flowchart TD
    C["tools/call 도착"] --> V{"요청 구조·도구 이름이 올바른가?"}
    V -->|"아니오"| P["프로토콜 오류<br/>JSON-RPC error"]
    V -->|"예"| X{"실행 성공?"}
    X -->|"예"| OK["결과 content"]
    X -->|"아니오"| E["isError: true + 고칠 방법 설명"]
    E --> M["모델이 파라미터 수정 후 재시도"]
```
```mermaid
sequenceDiagram
    participant M as 모델
    participant S as MCP 서버
    M->>S: book_flight(date: 2024-01-01)
    S-->>M: isError: 날짜는 미래여야 함
    M->>S: book_flight(date: 2026-12-25)
    S-->>M: 예약 완료
```

## 예시
```json
{"result": {"content": [{"type": "text",
  "text": "Invalid departure date: must be in the future. Current date is 08/08/2025."}],
  "isError": true}}
```
- 사내 경비 도구가 "금액이 한도를 초과함. 최대 50만 원"을 `isError`로 알리면 모델이 금액을 나누어 재제출하거나 사용자에게 안내.
- 교육 포인트: "에러 메시지는 AI의 사용 설명서"라는 점 — 사람용 메시지와 AI용 메시지의 차이.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프로토콜 오류 | 요청 구조 문제, JSON-RPC `error`, 모델이 고치기 어려움 |
| 도구 실행 오류 | `isError: true` 결과, 모델이 자기 수정 가능 |
| HTTP 상태 오류 | 전송층 오류(예: 400, 403) |
| [is_error 플래그](#is-error-flag) | Claude API 쪽 같은 아이디어 |

## 더 읽을거리
- [MCP 사양: Tools (draft)](https://modelcontextprotocol.io/specification/draft/server/tools.md) — Error Handling과 Security Considerations 절을 확인.
- [Handle tool calls (Claude 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) — `is_error` 처리와 instructive 오류 메시지 권고를 확인.
