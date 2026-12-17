# worktree 종료 시 정리 규칙

> `claude --worktree`로 만든 worktree는 세션을 끝낼 때 **변경 여부를 검사해 자동 삭제하거나 유지·삭제를 묻는다.** 작업이 남아 있으면 지우기 전에 반드시 묻는 안전장치가 있다.

## 쉽게 말하면
호텔 퇴실 때 직원이 방을 확인한다. 아무것도 안 건드렸으면 바로 정리하고, 짐이 남았으면 "두고 가시겠어요, 버릴까요?" 하고 묻는다. 그런데 **금고 안 개인 물건(gitignore 파일)은 짐으로 세지 않으니** 직접 챙겨야 한다.

## 자세히
(Claude Code *worktrees* 문서, 2026-12-17 직접 읽음)
- **검사 대상**: 변경·추적되지 않은 파일, 체크아웃된 서브모듈 안의 미커밋 작업, 새 커밋. **gitignore된 파일(`.env` 등)은 세지 않아** 종료 시 사라질 수 있다 → 필요한 건 미리 복사.
- **경우별 동작**
  | 상황 | 동작 |
  |---|---|
  | 같은 worktree에 다른 세션이 있음 | 삭제를 골라도 worktree·브랜치 유지 |
  | 깨끗함 + 이름 없는 세션 | worktree와 브랜치 자동 삭제 |
  | 깨끗함 + 이름 붙은 세션 | 먼저 물어봄(나중에 쓰려고 보존 가능) |
  | 작업이 남아 있음 | 유지/삭제 질문. 삭제하면 디렉터리·브랜치·작업이 모두 사라짐 |
  | 다른 브랜치가 체크아웃되어 커밋이 있음 | 질문. 어느 쪽이든 그 브랜치와 커밋은 보존 |
  | 상태를 확인할 수 없음 | 자동 삭제하지 않고 질문 |
- **비대화형(`-p`)**: 종료 질문이 없어 정리하지 않고, 생성 때 건 잠금(lock)이 남는다. 나중 세션의 오래된 잠금 청소가 풀어 주거나, 직접 `git worktree unlock` 후 `git worktree remove`.
- **서브에이전트·백그라운드 worktree**: 주기적 청소가 `cleanupPeriodDays`보다 오래된 것만 지운다. 작업이 남았거나 수동으로 만든(`.claude/worktrees/` 밖) worktree는 건드리지 않는다.
- **재사용 주의**: `git worktree remove` 후 같은 이름을 다시 쓰면 `worktree-<name>` 브랜치를 **병합 안 된 커밋 확인 없이 덮어쓴다.** 먼저 push 또는 merge. 잃었다면 `git fsck --no-reflogs`.
- 재개: `claude --worktree <name> --resume <session-id>`.

## 그림으로 보기
```mermaid
flowchart TD
    E["세션 종료"] --> Q{"변경·새 커밋 있음?"}
    Q -->|"없음, 이름 없는 세션"| D["자동 삭제"]
    Q -->|"없음, 이름 있는 세션"| A["유지할지 질문"]
    Q -->|"있음"| K["유지/삭제 질문"]
    K -->|"유지"| R["나중에 --resume"]
    K -->|"삭제"| X["디렉터리·브랜치·작업 삭제"]
```
```mermaid
flowchart LR
    I[".env 같은 gitignore 파일"] -->|"변경 검사에서 제외"| L["삭제 시 소실 위험"]
    L --> C["종료 전에 복사해 두기"]
```

## 예시
- 긴 작업을 내일 이어가려면 이름을 붙여 시작하고 종료 질문에서 "유지"를 고른 뒤 `claude --worktree auth --resume <id>`.
- 자동화 스크립트(`-p`)로 만든 worktree는 끝나도 남으므로 `git worktree list`로 확인해 `git worktree remove`로 정리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [worktree remove·prune](#worktree-remove-prune) | git 명령으로 직접 정리. 이 글은 Claude의 자동 판단 |
| [에이전트별 worktree](#worktree-per-agent) | 운영 방식 전반 |
| [worktree lock](#worktree-lock) | 삭제·이동 방지 장치 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/worktrees) — Clean up worktrees 절(직접 읽음).
