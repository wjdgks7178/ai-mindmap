# 한 브랜치 한 worktree 규칙

> `git worktree`에서는 **같은 브랜치를 두 worktree에서 동시에 체크아웃할 수 없다.** `-f`로 우회할 수 있지만 권하지 않는다.

## 쉽게 말하면
같은 책 한 권을 두 사람이 동시에 편집해 같은 쪽을 고치면 충돌하니, 한 권은 한 사람만 갖게 하는 안전장치다.

## 자세히
(git-worktree 매뉴얼 직접 확인.)
- `git worktree add ../second main`은 `main`이 다른 worktree에 체크아웃돼 있으면 **실패**한다.
- `-f/--force`로 안전장치를 무시할 수 있다. 이미 다른 worktree에 배정됐으나 사라진 경로도 `--force`로 덮고, **잠긴** 누락 경로는 `--force`를 두 번 쓴다.
- 새 브랜치를 만들며 추가: `git worktree add -b emergency-fix ../temp master`.
- worktree들은 저장소를 공유한다(`refs/`는 공유, `HEAD`·`index` 같은 가짜 ref는 worktree별). 클론이나 이력 복제는 필요 없다.
- 에이전트 병렬 작업에서 각 에이전트에 별도 브랜치와 별도 worktree를 주면 충돌 없이 동시에 작업한다([작업당 브랜치](#branch-per-agent-task)).

## 그림으로 보기
```mermaid
flowchart TD
  R["저장소"] --> W1["worktree 1: branch A"]
  R --> W2["worktree 2: branch B"]
  X["worktree 3: branch A 요청"] -.->|거부| W1
```

## 예시
```bash
git worktree add -b agent-1 ../agent-1 main
git worktree add -b agent-2 ../agent-2 main
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 한 브랜치 한 worktree | 동시 편집 충돌 방지 |
| --force | 안전장치 해제 |

## 더 읽을거리
- [Git: git-worktree](https://git-scm.com/docs/git-worktree) — 직접 읽음.
