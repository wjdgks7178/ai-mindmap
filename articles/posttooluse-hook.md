# PostToolUse 훅

> 도구 호출이 성공한 직후에 실행되는 Claude Code 훅. 파일 수정 뒤 자동 포맷, 결과 로깅, Claude에게 추가 맥락 전달 같은 "사후 처리"에 쓴다. 이미 실행된 도구는 되돌릴 수 없다.

## 쉽게 말하면
식당에서 요리가 나온 뒤 "접시를 닦고 영수증을 찍어 주는 담당"이다. 요리를 못 만들게 막지는 못하지만(그건 주문 전 단계), 나온 결과를 정리하거나 홀 직원(Claude)에게 "이 요리엔 견과류 들어갔어요"라고 알려 줄 수 있다.

## 자세히
(출처: Claude Code 공식 Hooks 문서의 PostToolUse 절을 열어 확인, 2026-12-04. 문서 앞부분 약 10만 자 범위만 읽어 전체 스키마는 확인하지 못했다.)
- **언제 실행**: 도구 호출이 **성공한 뒤**. matcher는 도구 이름(예: `Edit|Write`)으로 거른다([훅 matcher](#hook-matcher)).
- **입력**: 공통 필드 + `tool_name`, `tool_input`(Edit·Write면 `tool_input.file_path`), `tool_use_id`. 문서의 스키마에는 `tool_response`도 있다고 하나 내가 읽은 범위에서는 잘려 있었다.
- **할 수 있는 일**: 최상위 `"decision": "block"` + `reason`으로 Claude에게 피드백, `hookSpecificOutput.additionalContext`로 도구 결과 옆에 맥락 추가. 출력 변경 필드(`updatedToolOutput` 등)는 확인하지 못했으니 전체 문서를 본다.
- **종료 코드 2**: 도구가 이미 실행됐으므로 아무것도 막지 않는다. stderr가 Claude에게 보일 뿐이다. 다른 비0 코드는 비차단 오류.
- **한계**: 호출을 되돌릴 수 없다. 막으려면 [PreToolUse 훅](#pretooluse-hook).
- **대표 용도**: 수정한 파일에 prettier 같은 포맷터 실행, 테스트·린트 결과를 `additionalContext`로 전달, 감사 로그 기록.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as Claude
  participant T as 도구 (Edit)
  participant H as PostToolUse 훅
  C->>T: 파일 수정
  T-->>C: 성공 결과
  T->>H: tool_input, tool_name 전달
  H->>H: 포맷·로그
  H-->>C: additionalContext 또는 block 피드백
```
```mermaid
flowchart LR
  PRE["PreToolUse: 실행 전 · 차단 가능"] --> RUN["도구 실행"]
  RUN --> POST["PostToolUse: 실행 후 · 되돌릴 수 없음"]
```

## 예시
```json
{"hooks":{"PostToolUse":[{"matcher":"Edit|Write","hooks":[
 {"type":"command","command":"${CLAUDE_PROJECT_DIR}/.claude/hooks/format.sh"}]}]}}
```
```bash
#!/bin/bash
FILE=$(jq -r '.tool_input.file_path')
npx prettier --write "$FILE" >/dev/null 2>&1
exit 0
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PostToolUse | 성공 후 처리, 되돌릴 수 없음 |
| [PreToolUse 훅](#pretooluse-hook) | 실행 전 차단·수정 가능 |
| PostToolUseFailure | 도구 호출이 실패한 뒤의 이벤트 |
| [permissionDecision](#permission-decision) | 실행 전 허용 판정(PreToolUse) |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — PostToolUse 절과 포맷 예제(열어서 확인).
