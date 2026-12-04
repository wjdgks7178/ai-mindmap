# 훅 if 필드

> 훅 핸들러에 붙이는 조건. 권한 규칙 문법(`Bash(git *)`, `Edit(*.ts)`)으로 도구 이름과 인자를 함께 맞춰, matcher보다 더 좁게 훅 실행 대상을 고른다.

## 쉽게 말하면
matcher가 "택배 기사만"이라면 if는 "택배 기사 중에서도 냉동 상품을 든 사람만"이다. 훅은 실행 비용이 있으므로(스크립트 실행, 시간) 정말 필요한 호출에만 돌게 하는 것이 낫다.

## 자세히
(출처: Claude Code 공식 Hooks 문서를 열어 확인, 2026-12-04. 문서 앞부분 약 10만 자 범위만 읽음.)
- **형식**: 핸들러 객체에 `"if": "Bash(git *)"`처럼 쓴다. 예: `{"type":"command","if":"Bash(git *)","command":"..."}`.
- **문법**: [권한 규칙 문법](https://code.claude.com/docs/en/permissions)을 그대로 쓴다. 파일 도구는 `Edit(src/**)`가 작업 디렉터리의 `src`만, 어느 깊이든 맞추려면 `Edit(**/src/**)`.
- **규칙은 정확히 하나**: `&&`·`||`·목록이 없다. 여러 조건이 필요하면 핸들러를 따로 둔다.
- **적용 이벤트**: `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PermissionRequest`, `PermissionDenied`, `PreSkillShellCommand`. 다른 이벤트에서는 훅이 아예 실행되지 않는다.
- **Bash 처리**: 명령을 하위 명령으로 쪼개고 앞쪽 `VAR=value` 대입을 벗기며 `$()`·백틱 안의 명령도 검사한다. `Bash(rm *)`은 `echo $(rm -rf /)`에도 맞는다.
- **한계**: 문서는 best-effort라고 못 박는다. 확실한 허용·거부는 권한 시스템(permission rules)으로 한다.
- **matcher와의 관계**: 먼저 [훅 matcher](#hook-matcher)로 도구를 거르고, if로 인자를 좁힌다.

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출"] --> M{"matcher: 도구 이름"}
  M -->|"맞음"| I{"if: Bash(git *) 인자까지"}
  I -->|"맞음"| H["훅 실행"]
  I -->|"안 맞음"| S["건너뜀"]
  M -->|"안 맞음"| S
```
```mermaid
flowchart LR
  B["Bash 명령: A=1 git push && rm x"] --> P["하위 명령 분리, VAR= 제거"]
  P --> R1["git push → Bash(git *) 맞음"]
  P --> R2["rm x → Bash(rm *) 맞음"]
```

## 예시
```json
{"matcher":"Bash","hooks":[
 {"type":"command","if":"Bash(git push *)","command":"./confirm-push.sh"},
 {"type":"command","if":"Bash(rm *)","command":"./block-rm.sh"}]}
```
`git push` 때만 확인 스크립트가, `rm`일 때만 차단 스크립트가 돈다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| if | 이름+인자를 권한 규칙 문법으로 판단 |
| [훅 matcher](#hook-matcher) | 도구 이름만 판단 |
| 권한 규칙(allow/deny) | 훅이 아닌 확정적 허용·거부 |
| [permissionDecision](#permission-decision) | 훅이 내리는 판정 결과 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — The `if` field(열어서 확인).
