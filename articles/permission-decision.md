# permissionDecision

> PreToolUse 훅이 JSON 출력으로 도구 호출의 운명을 정하는 필드. 값은 `allow`·`deny`·`ask`·`defer`이고 이유 문구를 함께 줄 수 있다.

## 쉽게 말하면
경비원이 방문객에게 "통과", "출입 금지", "담당자에게 확인", "일단 보류" 중 하나를 외치는 것이다. 훅은 도구가 실행되기 직전의 경비원이다.

## 자세히
(출처: Claude Code 공식 Hooks 문서를 열어 확인, 2026-12-04. 문서 앞부분만 읽었고, 문서 자체가 일부 값의 세부 의미는 뒷부분을 보라고 하므로 `allow`·`ask`·`defer`의 상세 동작은 확인하지 못했다.)
- **형식**: 훅이 표준 출력에 JSON을 내보낸다.
```json
{"hookSpecificOutput":{"hookEventName":"PreToolUse",
 "permissionDecision":"deny",
 "permissionDecisionReason":"Destructive command blocked by hook"}}
```
- **값**: `allow`, `deny`, `ask`, `defer`와 선택 항목 `permissionDecisionReason`. 이유는 거부 시 Claude에게 전달되어 다음 시도를 바꾸게 한다(문서 예시는 deny).
- **JSON 없이 종료 0**: 결정이 없다는 뜻이라 일반 권한 흐름이 그대로 적용된다.
- **차단하는 방법**: `continue: false`로는 `PreToolUse` 호출이 막히지 않는다. `permissionDecision: "deny"`를 써야 한다.
- **종료 코드 2**: PreToolUse에서 종료 코드 2는 호출을 차단하고 stderr가 Claude에게 보이는 이유가 된다. stdout JSON이 `"allow"`여도 종료 코드 2가 이긴다. 다른 0이 아닌 코드(예 1)는 차단하지 않는 오류다([onFailure block 옵션](#hook-onfailure-block) 참조).
- **설계 팁(제안)**: 이유 문구를 [도구 오류 메시지 설계](#tool-error-messages)처럼 구체적으로 — "git push는 main에 금지, 작업 브랜치에서 하세요".
- **한계**: 훅은 보조 장치이고 확정적 거부는 권한 규칙으로 한다.

## 그림으로 보기
```mermaid
flowchart TD
  T["도구 호출 직전"] --> H["PreToolUse 훅"]
  H --> D{"permissionDecision"}
  D -->|"deny"| X["차단, 이유를 Claude에 전달"]
  D -->|"allow"| A["허용 흐름"]
  D -->|"ask"| Q["사용자에게 확인"]
  D -->|"없음·exit 0"| N["일반 권한 흐름"]
```
```mermaid
flowchart LR
  E2["exit code 2"] --> B["항상 차단"]
  J["stdout JSON allow"] -.->|"무시됨"| B
```

## 예시
```bash
#!/bin/bash
cmd=$(jq -r '.tool_input.command' <<<"$(cat)")
if [[ "$cmd" == rm* ]]; then
  echo "Blocked: rm commands are not allowed" >&2
  exit 2
fi
exit 0
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| permissionDecision(JSON) | 판정 4종과 이유를 구조화해서 반환 |
| 종료 코드 2 | 이유를 stderr로 주는 단순 차단 |
| [훅 if 필드](#hook-if-field) | 훅이 돌지 말지를 결정 |
| [PreToolUse 훅](#pretooluse-hook) | 이 판정이 쓰이는 이벤트 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — PreToolUse decision output, 종료 코드 2(열어서 확인).
