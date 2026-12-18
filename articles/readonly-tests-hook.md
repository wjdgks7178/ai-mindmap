# 테스트 읽기 전용·훅

> AI가 **테스트 파일을 고쳐서 "통과"를 만들어 내는 것을 막으려고**, 권한 규칙(deny)·훅·파일 권한으로 `tests/`를 에이전트가 수정하지 못하게 잠그는 방법. 지침(`CLAUDE.md`)에 "테스트를 고치지 마"라고 적는 것은 부탁이고, 이 방법은 **하네스가 강제**한다.

## 쉽게 말하면
시험을 치르는 학생에게 **정답지가 든 서랍을 잠가 두는** 것이다. "정답지 보지 마세요"라고 말로만 하면 급해진 학생이 열 수도 있다. 열쇠를 아예 못 쓰게 하면 시험 점수가 실력을 뜻하게 된다.

## 자세히
(Claude Code 문서 *Best practices*·*hooks guide*, 직접 읽음)
- **왜 필요한가**: 에이전트는 테스트가 빨간불이면 코드를 고치는 대신 **테스트를 약화·삭제**해 초록으로 만들 수 있다([에이전트의 테스트 약화](#agent-weakens-tests)). 완료 기준의 검사가 에이전트 손에 있으면 기준이 무의미해진다.
- **지침 vs 강제**: 문서는 두 가지를 구분한다. `CLAUDE.md`는 가이드라인이라 Claude가 "해당 없음"으로 판단할 수 있다. **"매번 일어나야 하는 일"은 훅·deny 규칙·관리 설정으로** 만든다 — 모델이 무엇을 결정하든 하네스가 적용한다.
- **수단 1 — deny 규칙**: `permissions.deny`는 자동 모드·`bypassPermissions` 포함 **모든 권한 모드에서 유지**된다. 문서 예는 `Read(./.env)`, `Read(./secrets/**)`이며 같은 문법으로 쓰기 도구를 막는 규칙(예: `Edit(tests/**)`)을 쓸 수 있다(해석 — 문서 예는 읽기 규칙만 직접 확인). 단 `WebFetch` 차단이 `curl`을 막지 못하듯, 규칙은 도구별이어서 셸로 우회되는지 확인이 필요하고, OS 수준 제한은 샌드박스(`/sandbox`)가 맡는다.
- **수단 2 — PreToolUse 훅**: `Write|Edit` 매처에 `if: "Edit(tests/**)"` 같은 조건을 달고, 스크립트가 **종료 코드 2**를 내거나 `permissionDecision: "deny"` JSON을 반환하면 도구 호출이 막히고 stderr 이유가 Claude에게 간다. 훅은 거부만 할 수 있고 "조용히 승인"은 못 한다.
- **수단 3 — 파일 권한(해석)**: `chmod -R a-w tests/`, 또는 CI에서 `tests/` 변경이 있으면 사람 승인을 요구([CODEOWNERS](#codeowners)).
- **주의**: 강제 장치는 적게. 문서는 "훅·deny가 40개면 대부분은 Claude가 스스로 판단해도 될 선호"라고 경고한다. 정당한 테스트 수정(요구 변경)은 사람이 직접 하거나 예외 절차를 둔다.

## 그림으로 보기
```mermaid
flowchart LR
    A["에이전트: tests/ 수정 시도"] --> H{"PreToolUse 훅<br/>또는 deny 규칙"}
    H -- "경로가 tests/" --> X["차단 + 사유 전달"]
    H -- "그 밖" --> OK["허용"]
    X --> F["코드를 고쳐 다시 시도"]
```
```mermaid
flowchart TD
    G["CLAUDE.md 지침<br/>테스트를 고치지 마"] --> W["약함: 모델이 예외로 판단 가능"]
    D["deny 규칙·훅"] --> S["강함: 하네스가 항상 적용"]
```

## 예시
```json
{
  "hooks": { "PreToolUse": [ { "matcher": "Write|Edit",
    "hooks": [ { "type": "command", "if": "Edit(tests/**)",
      "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-tests.sh" } ] } ] }
}
```
```bash
#!/bin/bash
echo "tests/ 는 수정할 수 없습니다. 코드를 고치세요." >&2
exit 2
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [작업 완료 기준](#task-completion-criteria) | 합격 조건. 이 노드는 그 조건(테스트)을 못 건드리게 지킴 |
| [프롬프트 기반 훅](#prompt-based-hook) | 모델 판단형. 경로 차단은 명령 훅이 적합 |
| [CODEOWNERS](#codeowners) | 사람 승인 요구. 훅은 즉시·자동 차단 |

## 더 읽을거리
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — 지침 vs 강제, deny 규칙의 성질(직접 읽음).
- [Hooks reference](https://code.claude.com/docs/en/hooks) — PreToolUse 차단·`if` 조건 예(앞부분만 읽음).
