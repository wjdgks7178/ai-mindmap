# 종료 코드 2 차단

> Claude Code 훅 스크립트가 종료 코드 2로 끝나면 해당 도구 호출이 차단되고, 표준 오류(stderr)에 쓴 문장이 Claude에게 거부 이유로 전달되는 가장 단순한 차단 신호.

## 쉽게 말하면
경비원이 말 없이 문을 막지 않고 "이 문은 직원 전용입니다, 옆문으로 가세요"라고 쪽지를 건네며 막는 것이다. 쪽지(stderr)를 받은 Claude는 다른 방법을 찾는다.

## 자세히
(출처: Claude Code 공식 Hooks 문서를 열어 확인, 2026-12-04.)
- **PreToolUse에서**: 종료 코드 2는 도구 호출을 **차단**하고, stderr가 Claude에게 이유로 보인다.
- **우선순위**: stdout JSON이 `"allow"`를 말해도 종료 코드 2가 이긴다.
- **다른 비0 코드(예 1)**: 차단하지 않는 오류다. 호출은 계속 진행된다. 실패 시에도 막으려면 [onFailure block 옵션](#hook-onfailure-block)(Claude Code v2.1.295+).
- **0이고 JSON 없음**: 결정 없음 — 일반 권한 흐름 계속([침묵은 승인이 아니다](#silence-is-not-approval)).
- **PostToolUse에서**: 도구가 이미 실행되었으므로 2도 아무것도 막지 못하고 stderr만 Claude에게 보인다([PostToolUse 훅](#posttooluse-hook)).
- **구조화된 대안**: JSON으로 `permissionDecision: "deny"`와 이유를 낼 수도 있다([permissionDecision](#permission-decision)). 단순 규칙은 종료 코드 2, 여러 값이 필요하면 JSON.

## 그림으로 보기
```mermaid
flowchart TD
  S["훅 스크립트 종료"] --> C{"종료 코드"}
  C -->|"2"| B["호출 차단 + stderr를 Claude에 전달"]
  C -->|"0"| N["결정 없음 또는 JSON 판정"]
  C -->|"1 등"| E["비차단 오류, 호출 진행"]
```
```mermaid
sequenceDiagram
  participant C as Claude
  participant H as 훅
  C->>H: Bash rm -rf 요청
  H-->>C: stderr "rm 금지" + exit 2
  C->>C: 다른 방법 시도
```

## 예시
```bash
#!/bin/bash
input=$(cat)
command=$(jq -r '.tool_input.command' <<<"$input")
if [[ "$command" == rm* ]]; then
  echo "Blocked: rm commands are not allowed" >&2
  exit 2
fi
exit 0
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 종료 코드 2 | stderr 이유 + 차단 |
| 종료 코드 1 | 비차단 오류 |
| [permissionDecision deny](#permission-decision) | JSON으로 같은 차단을 구조화 |
| [onFailure block](#hook-onfailure-block) | 비정상 실패까지 차단으로 승격 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — Exit code 2, PreToolUse(열어서 확인).
