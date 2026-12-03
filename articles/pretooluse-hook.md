# PreToolUse 훅

> Claude Code가 도구(Bash·Edit·MCP 도구 등)를 **실행하기 직전에 끼어들어 호출을 검사·차단**할 수 있는 훅이다. "CLAUDE.md에 적어 둔 부탁"이 아니라 **결정적으로 강제되는 규칙**을 만든다.

## 쉽게 말하면
공항 보안 검색대다. 비행기(도구 실행)에 타기 직전에 짐을 검사해서, 금지 물품이 있으면 통과시키지 않는다. 안내문("위험물 금지")을 붙이는 것과 달리 검색대는 **누가 무슨 말을 해도** 막는다.

## 자세히
(출처: Claude Code 공식 Hooks 문서를 열어 확인, 2026-12-03. 문서 일부(결정 제어 섹션 등)는 잘려서 `ask`·`updatedInput` 세부는 원문 대조 필요. 버전에 따라 다름.)
- **입력**: 훅은 stdin으로 JSON을 받는다. `hook_event_name`, `tool_name`(예 "Bash"), `tool_input`(Bash는 `command` 등, MCP 도구는 그 도구의 인자), `tool_use_id`, `cwd`, `permission_mode` 등.
- **matcher**: `tool_name` 필터. `"Bash"`(정확히), `"Edit|Write"`(둘 중 하나), `"mcp__memory__.*"`(해당 MCP 서버 도구 전체), `"*"` 또는 생략(전부). 더 세밀하게는 핸들러의 `if` 필드에 권한 규칙 문법(`"Bash(rm *)"`)을 쓴다.
- **차단 방법(둘 중 하나)**
  - **A. 종료 코드 2**: 이유를 stderr에 쓴다 → 호출이 막히고 Claude가 이를 도구 오류로 받는다.
  - **B. 종료 코드 0 + JSON**: `hookSpecificOutput.permissionDecision`에 `"allow"`·`"deny"`·`"ask"`(사용자에게 묻기)와 `permissionDecisionReason`.
- **종료 코드 규약**: 0=성공(출력 JSON 적용, 출력 없으면 **결정 없음** → 평소 권한 흐름), 2=차단 오류, 그 외(예 1)=비차단 오류(호출은 진행, 기록에 hook error 표시). **2는 JSON이 allow여도 막힌 채로 유지**, 침묵은 승인이 아니다.
- **주의**: 시간 초과된 `command` 훅은 기본적으로 차단하지 않는다 — 실패·시간 초과 때도 막으려면 `"onFailure": "block"`(v2.1.295 이상). 스크립트가 `jq`를 쓰면 설치돼 있어야 한다. 출력은 10,000자 상한.
- **용도**: 위험 명령(`rm -rf`, `git push --force`) 차단, 민감 파일 쓰기 차단, 정책 로깅, 승인 위임.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as Claude
  participant H as PreToolUse 훅
  participant T as 도구
  C->>H: tool_name·tool_input(JSON)
  alt 종료 코드 2 또는 deny
    H-->>C: 차단 + 이유(stderr)
  else 결정 없음
    H->>T: 평소 권한 흐름으로 실행
  end
```
```mermaid
flowchart LR
  X["종료 코드"] --> Z0["0: 성공·JSON 적용"]
  X --> Z2["2: 차단 오류"]
  X --> ZO["그 외: 비차단 오류"]
```

## 예시
`.claude/hooks/block-rm.sh`:
```bash
COMMAND=$(jq -r '.tool_input.command')
if echo "$COMMAND" | grep -q 'rm -rf'; then
  jq -n '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:"Destructive command blocked by hook"}}'
fi
```
설정: `{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","if":"Bash(rm *)","command":"${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh"}]}]}}`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PreToolUse | 실행 **전** 검사·차단 |
| PostToolUse | 실행 **후** 포맷·로그(이미 실행됨) |
| CLAUDE.md 지침 | 모델이 따르길 바라는 부탁(강제 아님) |
| [훅과 가드레일](#hooks-guardrails) | 훅 전반 |
| [훅 종료 코드 규약](#hook-exit-codes) | 0·2·기타의 의미 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — 입력 JSON, matcher, 차단 방법, 종료 코드(열어서 확인, 일부 구간 미열람).
