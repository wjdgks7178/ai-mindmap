# 훅 종료 코드 규약

> Claude Code 훅 스크립트가 끝날 때 돌려주는 **종료 코드(exit code)가 곧 신호**다. 0은 성공, 2는 "막아라", 그 밖의 값은 "오류는 났지만 진행"을 뜻한다.

## 쉽게 말하면
신호등이다. 초록(0)은 통과, 빨강(2)은 정지, 노랑 깜빡임(1 등)은 "문제가 있었다고 기록만 하고 진행". 빨강은 누가 "그냥 가도 돼"라고 말해도 바뀌지 않는다.

## 자세히
(출처: Claude Code 공식 Hooks 문서 PreToolUse 절, 2026-12-03 확인. 이벤트별로 의미가 다를 수 있어 해당 이벤트 문서를 확인할 것.)
| 종료 코드 | PreToolUse에서의 효과 |
|---|---|
| `0` | 성공. stdout의 JSON이 적용된다. 출력이 없으면 결정이 없는 것이라 **평소 권한 흐름**이 이어진다. |
| `2` | **차단 오류.** 호출이 막히고 stderr 내용이 Claude에게 도구 오류로 전달된다. |
| 그 외(예 `1`) | **비차단 오류.** 호출은 진행되고 기록에 `hook error` 알림이 뜬다. |
- **핵심 규칙 두 가지**: ① 종료 코드 2는 JSON이 `"allow"`라고 해도 **차단 상태 유지**. ② **침묵은 승인이 아니다** — 결정이 없으면 기본 권한 흐름이 계속된다.
- **자주 하는 실수**: 차단하려고 `exit 1`을 쓰는 것. 1은 비차단이라 호출이 **그대로 실행**된다. 차단은 `exit 2` 또는 `exit 0` + `permissionDecision: "deny"` JSON. 한 훅에서는 **둘 중 하나만** 쓴다.
- **이유 전달**: 2로 막을 때 stderr에 쓴 문장이 모델에게 보인다 → "왜 막혔고 대신 무엇을 하라"를 적으면 모델이 다른 방법을 찾는다.
- **시간 초과**: `command` 훅이 시간 초과되면 기본은 차단하지 않는다. 막으려면 `"onFailure": "block"`(v2.1.295 이상).

## 그림으로 보기
```mermaid
flowchart TD
  H["훅 스크립트 종료"] --> C{"종료 코드"}
  C -->|"0"| A["JSON 적용 · 없으면 평소 권한 흐름"]
  C -->|"2"| B["호출 차단 · stderr를 Claude에게"]
  C -->|"1 등"| N["호출 진행 · hook error 표시"]
```
```mermaid
flowchart LR
  J["JSON: allow"] --> E2["그래도 exit 2면"]
  E2 --> BL["차단 유지"]
```

## 예시
```bash
#!/bin/bash
cmd=$(jq -r '.tool_input.command')
if [[ "$cmd" == rm* ]]; then
  echo "Blocked: rm 금지. 휴지통 이동 스크립트를 사용하세요" >&2
  exit 2        # 차단
fi
exit 0          # 결정 없음 → 평소 권한 흐름
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `exit 2` | 차단(강제) |
| `exit 1` | 오류 표시만, 호출은 진행 |
| `permissionDecision: deny` | 0으로 끝내며 JSON으로 거부 |
| [PreToolUse 훅](#pretooluse-hook) | 이 규약이 적용되는 대표 훅 |
| [훅과 가드레일](#hooks-guardrails) | 훅 전반 개념 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — 종료 코드 표와 차단 예시(열어서 확인).
