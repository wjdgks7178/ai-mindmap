# onFailure block 옵션

> 훅 자체가 실패(실행 불가·시간 초과·오류 출력)했을 때 기본적으로는 도구 호출이 그냥 진행되는데, `"onFailure": "block"`을 주면 실패 시 호출을 막는 안전 우선(fail-closed) 설정.

## 쉽게 말하면
출입 검사기가 고장 났을 때 "검사 못 했으니 일단 통과"(fail-open)로 둘지, "검사 못 했으니 출입 금지"(fail-closed)로 둘지 정하는 스위치다. 보안 검사 훅이라면 후자가 안전하다.

## 자세히
(출처: Claude Code 공식 Hooks 문서를 열어 확인, 2026-12-04. 버전 요건은 문서 기준이며 바뀔 수 있다.)
- **설정**: `command`·`http`·`mcp_tool` 훅에 `"onFailure": "continue"` 또는 `"block"`. Claude Code v2.1.295 이상(`mcp_tool`은 v2.1.328 이상)이 필요하다고 문서에 적혀 있다.
- **기본 동작**: 훅이 실패하거나 시간 초과되면 보통 동작을 **진행**시킨다. `block`이면 실패가 동작을 막고, PreToolUse에서는 도구 호출을 막는다.
- **실패로 치는 경우**: 훅을 시작할 수 없음, 종료 코드가 0도 2도 아님, HTTP 오류·2xx 아님, MCP 서버 오류, 시간 초과, 잘못된 출력.
- **onFailure 없이 시간 초과**: PreToolUse 훅이 시간 초과되어도 호출을 막지 않는다.
- **적용 안 되는 이벤트**: `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle`, 그리고 백그라운드(`async`) 훅.
- **종료 코드와의 관계**: 종료 코드 2는 의도된 차단, 1 같은 다른 비0 코드는 비차단 오류 — `onFailure: "block"`이 있으면 이 비차단 오류도 차단으로 바뀐다([permissionDecision](#permission-decision)).
- **언제 쓰나(제안)**: 위험 명령 검사·비밀 유출 검사처럼 검사가 못 돌면 안전하지 않은 훅. 반대로 로깅·알림 훅은 실패해도 작업을 막지 않게 `continue`로 둔다. 스크립트가 불안정하면 `block`이 작업 정지를 부르니 훅 코드를 충분히 시험한다.

## 그림으로 보기
```mermaid
flowchart TD
  H["PreToolUse 훅 실행"] --> R{"결과"}
  R -->|"정상 0 또는 2"| N["판정대로"]
  R -->|"실패·시간 초과"| F{"onFailure"}
  F -->|"기본/continue"| P["호출 진행 (fail-open)"]
  F -->|"block"| B["호출 차단 (fail-closed)"]
```
```mermaid
flowchart LR
  S["보안 검사 훅"] --> S1["block 권장"]
  L["로깅·알림 훅"] --> L1["continue 권장"]
```

## 예시
```json
{"matcher":"Bash","hooks":[{
  "type":"command","command":"node",
  "args":["${CLAUDE_PROJECT_DIR}/.claude/hooks/check-command.js"],
  "onFailure":"block"}]}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| onFailure block | 훅 오류·시간 초과 시 차단 |
| [permissionDecision deny](#permission-decision) | 훅이 정상 실행되어 내린 거부 |
| fail-open / fail-closed | 실패 시 통과 / 차단 일반 개념 |
| [PreToolUse 훅](#pretooluse-hook) | 이 옵션이 의미 있는 대표 훅 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — onFailure, 종료 코드(열어서 확인).
