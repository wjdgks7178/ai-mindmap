# Stop 훅으로 검증 강제

> Claude Code가 **"다 끝났다"며 멈추려는 순간**에 실행되는 `Stop` 훅으로 테스트·검사를 돌리고, 통과하지 못하면 이유를 되돌려 **계속 일하게 만드는** 장치. 지침(CLAUDE.md)이 "끝내기 전에 테스트하라"고 부탁하는 것이라면, Stop 훅은 그것을 **빠뜨릴 수 없게 강제**한다.

## 쉽게 말하면
작업 퇴근 도장을 찍기 직전에 경비원이 "점검표 다 채웠습니까?"라고 막아서는 것과 같다. 직원(AI)이 깜빡해도 경비원(훅)은 매번 확인하고, 미완이면 "이 항목이 남았다"고 돌려보낸다.

## 자세히
(Claude Code 문서 "Automate actions with hooks"를 2026-12-18에 직접 읽음)
- **훅이란**: Claude Code 수명주기의 특정 시점에 실행되는 사용자 정의 쉘 명령. LLM이 실행하기로 "선택"하는 것이 아니라 **항상** 일어나는 **결정적** 제어다.
- **세 종류**
  - `command`: 쉘 명령. 종료 코드 **2**면 차단하고 stderr 문구를 Claude에게 피드백(이벤트에 따라 사용자에게 표시되거나 무시).
  - `prompt`: Claude 모델이 **한 번** 판단해 `{"ok": true|false, "reason": ...}`를 JSON으로 반환. `Stop`/`SubagentStop`에서 `ok:false`면 `reason`이 Claude에게 돌아가 **계속 작업**한다. `"impossible": true`를 같이 주면 "충족 불가능한 조건"으로 보고 멈춤을 허용.
  - `agent`(실험적): 서브에이전트가 파일을 읽고 명령을 돌리며 **최대 50턴**까지 검증. 문서 예시는 "단위 테스트가 모두 통과하는지 실행해 확인"(`timeout` 120). 테스트 실행에는 `Bash(npm test *)` 같은 허용 규칙이 필요.
- **무한 루프 방지**: Stop 훅이 **연속 8번** 차단하면(그 사이 Claude의 도구 호출이 없으면) Claude Code가 훅을 무시하고 경고와 함께 턴을 끝낸다. 스크립트는 입력 JSON의 **`stop_hook_active`**가 `true`면 `exit 0`으로 멈춤을 허용해야 한다. 정말 더 필요하면 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`으로 상한을 올린다.
- **언제 prompt, 언제 agent**: 훅 입력만으로 판단 가능하면 prompt, **코드베이스의 실제 상태**를 확인해야 하면 agent. 운영 환경에는 command 훅이 권장된다(agent 훅은 변경될 수 있음).
- **설정 위치**: 프로젝트 `.claude/settings.json`, 전역 `~/.claude/settings.json`. 조직이 `allowManagedHooksOnly`를 켜면 사용자·프로젝트 훅은 실행되지 않는다.

## 그림으로 보기
```mermaid
flowchart TD
    A["Claude: 작업 끝났다고 판단"] --> H["Stop 훅 실행"]
    H --> V{"검증 통과?"}
    V -->|"예 ok:true"| S["종료 허용"]
    V -->|"아니오 ok:false + reason"| B["reason을 Claude에 전달"]
    B --> W["Claude가 계속 작업"]
    W --> A
    V -.->|"연속 8회 차단"| C["상한 도달: 훅 무시하고 종료"]
```
```mermaid
sequenceDiagram
    participant C as Claude
    participant H as Stop 훅(agent)
    C->>H: 멈추려 함
    H->>H: 테스트 실행
    H-->>C: ok:false 2개 실패
    C->>C: 수정
    C->>H: 다시 멈추려 함
    H-->>C: ok:true
```

## 예시
```json
{"hooks": {"Stop": [{"hooks": [{"type": "agent",
  "prompt": "Verify that all unit tests pass. Run the test suite and check the results. $ARGUMENTS",
  "timeout": 120}]}]}}
```
- "문서만 고쳤다"며 끝내려는 에이전트에게 매번 테스트·린트를 돌려 증거(통과 출력)를 요구.
- 교육 포인트: "AI가 완료를 선언"하는 것과 "검증이 완료를 확인"하는 것을 분리하는 설계 원칙([검증 증거](#verification-evidence)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Stop 훅 | 멈추기 직전 자동 검증, 예외 없음 |
| [CLAUDE.md](#claude-md-vs-hook) | 지침(예외 허용, 잊을 수 있음) |
| [/goal 조건](#goal-condition) | 별도 모델이 매 턴 완료 조건을 판정 |
| PreToolUse 훅 | 도구 실행 **전**에 차단·허용 |

## 더 읽을거리
- [Automate actions with hooks (Claude Code 문서)](https://code.claude.com/docs/en/hooks-guide) — Stop 훅, prompt·agent 훅, `stop_hook_active`, 8회 상한을 확인.
