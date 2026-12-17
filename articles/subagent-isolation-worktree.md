# 서브에이전트 worktree 격리 (isolation: worktree)

> 커스텀 서브에이전트의 frontmatter에 `isolation: worktree`를 쓰면 **그 서브에이전트가 자기 전용 worktree에서 일해**, 병렬 편집이 서로 충돌하지 않는다.

## 쉽게 말하면
팀장이 일을 세 명에게 나눠 줄 때 서류 한 묶음을 같이 돌리면 서로 고친 걸 덮어쓴다. 각자에게 **복사본**을 주고 끝나면 팀장이 결과만 모아 보면 된다. 서브에이전트마다 복사본(worktree)을 주는 설정이다.

## 자세히
(Claude Code *worktrees* 문서, 2026-12-17 직접 읽음)
- **켜는 법**: Claude에게 "에이전트마다 worktree를 써"라고 요청하거나, `.claude/agents/`의 서브에이전트 파일에 지정한다.
  ```markdown
  ---
  name: refactorer
  description: Applies mechanical refactors across many files
  isolation: worktree
  ---
  Apply the requested refactor across every affected file, then run the tests and report the results.
  ```
- **종료 처리**: 서브에이전트가 끝나면 git으로 검사한다. 변경 파일·추적 안 된 파일·새 커밋이 있으면 worktree를 남겨 두었다가 주기적 청소 대상이 될 때까지 유지, `git status`가 깨끗하고 새 커밋이 없으면 바로 삭제할 수 있다.
- **기준 브랜치**: `--worktree`와 같다. 기본은 저장소 기본 브랜치에서 분기, 내 진행 중인 작업 위에서 하려면 `worktree.baseRef: "head"` → [기준점](#worktree-base-ref).
- **함정 하나**: `.claude/worktrees/` 기본 위치의 서브에이전트 worktree에서는, 서브에이전트가 **worktree 루트의 `CLAUDE.md`·`.claude/rules/`를 읽어 들이지 않는다**(시작 시 지침은 메인 대화에서 가져옴). worktree의 브랜치에서 그 파일이 달라도 마찬가지.
- **격리 강제**: 격리된 세션이 만든 모든 서브에이전트에도 메인 체크아웃 편집·git 리다이렉트 차단이 같이 적용된다.
- **청소**: 주기적 청소가 `cleanupPeriodDays`보다 오래된 서브에이전트·백그라운드 worktree를 지운다(작업이 남은 것 제외). 생성 시 건 lock은 프로세스가 끝난 세션 것이면 청소가 풀어 준다.
- 해석: 파일이 겹칠 수 있는 병렬 작업(대규모 리팩터링, 여러 모듈 동시 수정)에는 켜고, 읽기만 하는 조사용 서브에이전트에는 불필요하다.

## 그림으로 보기
```mermaid
flowchart TD
    M["메인 세션"] --> S1["서브에이전트 1: worktree A"]
    M --> S2["서브에이전트 2: worktree B"]
    S1 --> R1["보고: 변경 요약"]
    S2 --> R2["보고: 변경 요약"]
    R1 --> M
    R2 --> M
```
```mermaid
flowchart LR
    E["서브에이전트 종료"] --> C{"변경·커밋 있음?"}
    C -->|"없음"| D["worktree 바로 삭제 가능"]
    C -->|"있음"| K["유지 → 기간 지나면 청소"]
```

## 예시
- `refactorer` 서브에이전트 3개에 서로 다른 디렉터리의 API 이름 변경을 맡기고 각자 테스트까지 돌린 뒤 보고하게 한다.
- 조사만 하는 `code-reader`에는 `isolation`을 쓰지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [서브에이전트](#subagents) | 일을 위임하는 구조. 격리는 그 편집 공간 분리 |
| [에이전트별 worktree](#worktree-per-agent) | 세션 단위. 이 글은 서브에이전트 단위 |
| [worktree 정리 규칙](#worktree-cleanup-rules) | 종료·청소 동작 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/worktrees) — Isolate subagents with worktrees 절(직접 읽음).
