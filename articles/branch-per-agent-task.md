# 에이전트 작업별 브랜치

> AI 에이전트에게 작업을 맡길 때마다 독립 브랜치(필요하면 독립 작업 폴더인 worktree)를 만들어, 결과가 나쁘면 브랜치째 버리고 좋으면 검토 후 합치는 습관. 여러 에이전트가 동시에 일해도 서로 변경이 섞이지 않는다.

## 쉽게 말하면
요리사 여러 명이 한 도마에서 동시에 일하면 서로 재료가 섞인다. 각자 자기 도마(브랜치·작업 폴더)를 주면 실수한 요리만 버리면 된다. 완성품만 최종 접시(main)에 올린다.

## 자세히
(Git worktree 공식 문서와 Claude Code 공통 워크플로 문서 직접 확인 2026-12. 다른 에이전트 도구는 확인하지 않았다.)
- **브랜치 하나로 시작**: `git switch -c ai/<작업이름>`으로 만든 뒤 에이전트에게 맡긴다. 끝나면 `git diff main...ai/<작업>`으로 검토 → 괜찮으면 `--ff-only` 또는 PR로 병합, 아니면 `git branch -D`로 폐기. 시작 전에 [커밋](#commit-before-ai-edit)해 두면 main이 안전하다.
- **동시 작업은 worktree**: `git worktree add <경로> [브랜치]`는 한 저장소에 작업 폴더를 여러 개 두어 **브랜치를 동시에 여러 개 체크아웃**한다. 기본 규칙으로 같은 브랜치를 두 worktree에서 동시에 체크아웃할 수 없다(`--force` 또는 `--detach`로 우회). 저장소는 공유되고(refs 공유, HEAD는 worktree별) 복제가 아니라 가볍다. 목록은 `git worktree list`, 제거는 `git worktree remove`(깨끗한 것만, 아니면 `--force`), 폴더를 직접 지웠다면 `git worktree prune`.
- **긴급 끼어들기 예(Git 문서)**: 리팩터링 중 급한 수정이 오면 stash 대신 `git worktree add -b emergency-fix ../temp master`로 임시 폴더를 만들어 고친 뒤 제거한다. 작업 중 파일은 건드리지 않는다.
- **Claude Code의 지원**: `claude --worktree feature-auth`로 이름 붙은 격리 worktree에서 세션을 시작한다. 다른 터미널에서 다른 이름으로 같은 명령을 쓰면 병렬 세션이 되며 편집이 충돌하지 않는다(문서). 저장소에 커밋이 최소 하나 있어야 한다.
- **주의(Git 문서)**: 다중 체크아웃은 문서가 "아직 실험적"이라 설명하고 서브모듈 지원이 불완전하며 슈퍼프로젝트에선 권하지 않는다. 같은 파일을 여러 브랜치가 고치면 합칠 때 [충돌](#merge-conflict-resolution)이 나므로 작업 범위를 파일 단위로 나눠 맡기는 편이 좋다.
- **이름 규칙(제안)**: `ai/<날짜>-<작업>`처럼 AI 작업임을 드러내고, 끝난 브랜치는 정기적으로 지운다. 원격 push 전에는 사람이 검토한다.

## 그림으로 보기
```mermaid
flowchart LR
  M["main"] --> B1["ai/fix-typo"]
  M --> B2["ai/restyle"]
  B1 -->|"검토 후"| M
  B2 -->|"마음에 안 듦: 폐기"| X["삭제"]
```
```mermaid
flowchart TD
  R["저장소 하나: refs 공유"] --> W1["worktree A: ai/task-a"]
  R --> W2["worktree B: ai/task-b"]
  R --> W0["main worktree: main"]
```

## 예시
문서 사이트에서 에이전트 A는 `docs/` 번역, 에이전트 B는 `scripts/` 정리를 맡는다. 각각 `git worktree add ../wt-docs -b ai/docs`, `git worktree add ../wt-scripts -b ai/scripts`로 폴더를 분리했다. 둘이 같은 파일을 건드리지 않아 충돌 없이 두 PR로 올렸다(가상 사례, 명령은 Git 문서 형식).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 에이전트별 브랜치 | 변경 이력을 격리 |
| worktree | 작업 폴더까지 분리해 동시에 체크아웃 |
| [git stash](#git-stash) | 한 폴더에서 변경을 잠시 치움 |
| [커밋 습관](#commit-before-ai-edit) | 시작 지점을 남기는 것 |

## 더 읽을거리
- [git-worktree 문서](https://git-scm.com/docs/git-worktree) — add·list·remove, 한 브랜치 한 worktree(직접 확인, 1차 출처).
- [Common workflows: parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/common-workflows) — `claude --worktree` 사용법(직접 확인).
