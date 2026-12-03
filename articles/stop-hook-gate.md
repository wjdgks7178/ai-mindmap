# Stop 훅 완료 게이트

> Claude Code가 **작업을 끝내려는 순간에 스크립트를 실행**하고, 그 스크립트가 종료 코드 2를 돌려주면 **끝내지 못하고 다시 일하게** 만드는 훅이다. "타입체크·테스트가 통과해야만 완료"를 모델의 의지가 아니라 하네스가 강제한다.

## 쉽게 말하면
퇴근 전 출입구의 검사대다. 직원이 "다 했어요"라고 해도 체크리스트(타입체크·테스트)가 통과하지 않으면 문이 안 열리고 "이게 아직 안 됐어요"라는 쪽지를 들려 자리로 돌려보낸다.

## 자세히
(출처: Claude Code 공식 문서 "Best practices"의 "Enforce the check with a Stop hook"을 열어 확인, 2026-12-03. 훅 세부는 Hooks 문서 확인.)
- **동작**: `Stop` 훅은 Claude가 턴을 끝내려 할 때마다 지정한 스크립트를 실행한다. 스크립트가 **종료 코드 2**로 끝나면 Claude는 다시 일하러 보내진다. **stderr에 출력된 내용이 Claude에게 "아직 못 끝낸 이유"로 전달**되므로 컴파일러 출력을 stderr로 보낸다.
- **설정 예(문서)**: `.claude/settings.json`
```json
{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"pnpm tsc --noEmit 1>&2 || exit 2"}]}]}}
```
  타입을 깨뜨리는 변경을 요청하면 Claude는 끝내지 않고 컴파일러 오류를 받아 `tsc`가 통과할 때까지 계속한다.
- **안전 상한**: 훅이 **연속 8번** 막고 그 사이 도구 호출이 없으면 Claude Code가 다음 차단을 무시하고 턴을 끝낸다(무한 루프 방지). 상한은 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 환경 변수로 조정.
- **강제 수준 비교(문서)**: 프롬프트로 부탁(모델이 스스로 판단) < `/goal`(별도 모델이 조건 확인) < **Stop 훅(하네스 강제)**. 모두에서 증거 요청이 좋다.
- **언제 쓰나**: "타입체크 통과" "린트 0건" 같은 **예외 없는 완료 조건**. 오래 걸리는 검사는 시간·비용을 늘리므로 빠른 검사만 게이트로 둔다(일반론).
- **함정**: 검사 자체가 깨졌거나(환경 문제) 항상 실패하면 모델이 헛수고를 한다. 훅 출력은 짧고 원인이 보이게.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as Claude
  participant H as Stop 훅
  C->>H: 턴을 끝내려 함
  H->>H: tsc --noEmit 실행
  alt 실패 exit 2
    H-->>C: stderr 오류 · 아직 못 끝냄
    C->>C: 수정 후 다시 시도
  else 통과 exit 0
    H-->>C: 종료 허용
  end
```
```mermaid
flowchart LR
  A["프롬프트 부탁"] --> B["/goal"] --> D["Stop 훅 강제"]
```

## 예시
- 타입 오류를 일부러 만들고 "이 함수 이름을 바꿔 줘"를 요청 → 훅이 타입 오류를 돌려보내 Claude가 모든 호출부를 고칠 때까지 종료하지 않음.
- 교육 활동: 훅 유무에 따라 "다 했다"고 보고한 시점에 실제 빌드가 통과하는지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Stop 훅 | 종료 시점에 검사하고 막음 |
| [PreToolUse 훅](#pretooluse-hook) | 도구 실행 직전에 막음 |
| `/goal` | 별도 모델이 조건 충족을 판단 |
| CI | 푸시·PR 이후 검사(사후) |
| [훅 종료 코드 규약](#hook-exit-codes) | 2가 차단이라는 규칙 |

## 더 읽을거리
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — Stop 훅 예시와 8회 상한(열어서 확인).
