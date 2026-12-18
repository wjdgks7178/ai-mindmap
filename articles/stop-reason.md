# stop_reason 읽기

> LLM API가 응답마다 돌려주는 **"왜 여기서 멈췄는가"** 꼬리표. Claude API에서는 `end_turn`·`max_tokens`·`stop_sequence`·`tool_use`·`pause_turn`·`refusal`·`model_context_window_exceeded` 일곱 값이 있고, 성공 응답마다 확인해 **쓸지·이어 갈지·다시 시도할지**를 정한다.

## 쉽게 말하면
택배 기사가 문 앞에서 "배달 완료", "물건이 너무 커서 일부만 놓고 감", "서명 필요하니 다시 올게요", "배달 거부"처럼 사유 쪽지를 남긴다고 생각하자. 사유를 안 읽고 상자만 열면 잘린 물건을 완성품으로 착각한다. `stop_reason`이 그 쪽지다.

## 자세히
(Anthropic 공식 문서 "Handling stop reasons"를 2026-12-18에 직접 읽음)
| 값 | 뜻 | 권장 처리 |
|---|---|---|
| `end_turn` | 자연스럽게 끝남 | 결과 사용 |
| `max_tokens` | 설정한 출력 한도에 닿음 | 한도를 올리거나 이어 쓰기 요청 |
| `stop_sequence` | 지정한 중단 문자열을 출력 | `response.stop_sequence`로 어느 것인지 확인 |
| `tool_use` | 도구 호출을 요청 | 도구를 실행하고 `tool_result`를 돌려줌 |
| `pause_turn` | 서버 도구 루프가 반복 한도(기본 10)에 닿아 일시정지 | 응답 내용을 그대로 assistant 메시지로 붙여 **같은 tools로** 다시 보냄(새 user 메시지 없이) |
| `refusal` | 모델이 응답을 거절. HTTP 200이며 오류가 아님 | `stop_details`로 정책 분류 확인 후 대체 모델 시도 등 |
| `model_context_window_exceeded` | 응답이 컨텍스트 창을 채움 | 출력이 잘린 것으로 취급 |
- **주의 1**: `max_tokens`에서 마지막 블록이 불완전한 `tool_use`면 더 큰 한도로 재시도한다. 잘린 도구 호출은 실행하면 안 된다.
- **주의 2**: 도구 결과 직후 `end_turn`이 빈 내용으로 올 수 있다. `tool_result` 바로 뒤에 텍스트를 붙이지 말고, 계속되면 새 user 메시지로 이어 가게 한다.
- **주의 3**: `pause_turn`이나 코드 실행 응답에 `container`가 있으면 그 ID를 다시 보내야 앞서 만든 파일이 유지된다.

## 그림으로 보기
```mermaid
flowchart TD
    R["응답 도착"] --> S{"stop_reason"}
    S -->|"end_turn / stop_sequence"| U["결과 사용"]
    S -->|"max_tokens / 창 초과"| T["잘림 처리<br/>한도 상향 또는 이어쓰기"]
    S -->|"tool_use"| C["도구 실행 후 tool_result 전달"]
    S -->|"pause_turn"| P["그대로 붙여 다시 전송"]
    S -->|"refusal"| F["정책 확인·대체 모델"]
```
```mermaid
sequenceDiagram
    participant App as 앱
    participant API as Claude API
    App->>API: 요청
    API-->>App: tool_use
    App->>App: 도구 실행
    App->>API: tool_result 포함 재요청
    API-->>App: end_turn 최종 답
```

## 예시
```python
match response.stop_reason:
    case "end_turn" | "stop_sequence": use(response)
    case "max_tokens": retry_with_bigger_limit()
    case "tool_use": run_tools_and_continue()
    case "pause_turn": resend_same_tools()
    case "refusal": log(response.stop_details)
```
- 장문 요약 앱: `max_tokens`로 끝난 결과를 완성본처럼 저장하는 버그가 가장 흔하다. 이어 쓰기 처리 필요.
- 교육 포인트: 에이전트 루프는 사실상 `tool_use`가 올 때까지 도는 반복문이라는 점을 설명하는 가장 쉬운 소재.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| stop_reason | 응답이 **왜** 끝났는지 |
| `max_tokens` 파라미터 | 출력 상한을 정하는 입력값 |
| [에이전트 루프](#agent-loop) | stop_reason `tool_use`를 따라 도는 구조 |
| `refusal` | 오류가 아닌 정상 응답의 한 종류 |

## 더 읽을거리
- [Handling stop reasons (Claude 플랫폼 문서)](https://platform.claude.com/docs/en/api/handling-stop-reasons) — 값 표·예제·주의사항을 열어 읽음.
