# tool_use_id

> Claude가 도구를 부를 때 붙이는 **도구 호출 블록의 고유 ID**(`tool_use` 블록의 `id`)와, 그 호출의 결과를 돌려줄 때 `tool_result` 블록에 그대로 적어 넣는 `tool_use_id`. **"이 결과는 어느 호출의 답인가"를 짝짓는 열쇠**다.

## 쉽게 말하면
식당에서 주문마다 번호표를 붙이는 것과 같다. 주방(도구)이 요리 3개를 한꺼번에 내놓아도 번호표가 있으면 "17번은 파스타, 18번은 샐러드"처럼 정확히 짝이 맞는다. 번호가 틀리면 엉뚱한 테이블에 음식이 간다.

## 자세히
(Anthropic 문서 "Handle tool calls"를 2026-12-18에 직접 읽음)
- **`tool_use` 블록**: `id`(이 호출의 고유 식별자, 예 `toolu_01A09…`), `name`(도구 이름), `input`(스키마에 맞는 입력). 응답의 `stop_reason`은 `tool_use`.
- **`tool_result` 블록**: `type: "tool_result"`, **`tool_use_id`**(어느 호출에 대한 답인지), 선택 `content`(문자열 또는 text·image·document·search_result 블록 목록), 선택 `is_error`(도구가 실패했거나 호출이 잘못됐을 때 `true`).
- **진행 순서**: ① 각 `tool_use`를 실행 ② 응답의 `content`를 **그대로** assistant 메시지로 이전 대화에 붙임 ③ 호출마다 하나씩 `tool_result`를 담은 user 메시지를 추가(**실패해도 결과는 반드시 돌려준다**) ④ **같은 `tools`**로 다시 요청 ⑤ 또 `tool_use`면 반복.
- **형식 규칙**: 결과 메시지는 호출 메시지 **바로 다음**에 와야 하고, 그 사이에 다른 메시지를 끼울 수 없다. user 메시지 안에서 `tool_result` 블록이 **맨 앞**, 텍스트는 그 **뒤**. 어기면 "tool_use ids were found without tool_result blocks immediately after" 오류가 난다.
- **특이점**: 다른 API처럼 `tool` 전용 역할이 없고, 도구 호출은 assistant 메시지, 결과는 **user 메시지 안의 블록**으로 들어간다.
- **보안 주의**: 도구 결과에는 웹 페이지·메일 같은 신뢰할 수 없는 내용이 섞일 수 있으니 `tool_result` 안에 가두고 시스템 프롬프트에 섞지 않는다(간접 프롬프트 인젝션 대비).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant C as Claude
    participant A as 앱
    C->>A: tool_use id=toolu_01 get_weather
    C->>A: tool_use id=toolu_02 get_time
    A->>A: 두 도구 실행
    A->>C: user 메시지 tool_result(toolu_01) + tool_result(toolu_02)
    C->>A: 최종 답
```
```mermaid
flowchart LR
    U["tool_use.id<br/>toolu_01A09..."] ===|"같은 값"| R["tool_result.tool_use_id<br/>toolu_01A09..."]
```

## 예시
```json
{"role": "user", "content": [
  {"type": "tool_result", "tool_use_id": "toolu_01A09q90qw90lq917835lq9",
   "content": "ConnectionError: weather API unavailable (HTTP 500)", "is_error": true}
]}
```
- 도구가 실패해도 오류 내용을 `is_error: true`로 돌려주면 Claude가 재시도하거나 사용자에게 상황을 설명한다. 오류 문구는 "failed"보다 "60초 뒤 재시도"처럼 다음 행동을 알려 주는 편이 좋다.
- 교육 포인트: 에이전트 루프를 "호출 번호표 + 결과 번호표" 한 쌍으로 설명하면 비개발자도 이해한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `tool_use.id` | 모델이 만든 호출 번호표 |
| `tool_use_id` | 결과 쪽에 적는 같은 번호표 |
| request_id | API 요청 하나의 추적용 ID(지원 문의용) |
| [Tool Runner](#tool-runner) | 이 짝짓기와 루프를 SDK가 대신 처리 |

## 더 읽을거리
- [Handle tool calls (Claude 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) — 필드, 형식 규칙, is_error 예제를 확인.
