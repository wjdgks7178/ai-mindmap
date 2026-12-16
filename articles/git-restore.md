# git restore

> 작업 폴더나 스테이징 영역의 **파일을 특정 상태로 되돌리는** 명령. `git checkout`이 맡던 "파일 되돌리기"를 분리해 이름을 명확히 한 명령이다.

## 쉽게 말하면
문서 편집 중 "이 파일만 마지막 저장본으로 되돌려"라고 지시하는 것이다. 단, 되돌리면 그 사이 고친 내용은 사라질 수 있어 신중해야 한다.

## 자세히
(Git 공식 문서 `git restore`, 2026-12-16 확인.)
- 형식: `git restore [--source=<트리>] [--staged] [--worktree] <경로>...`
- 기본: **작업 폴더(working tree)를 인덱스(스테이징)에서 복원**. `--staged`는 **인덱스를 HEAD에서 복원**(스테이징 취소). `--staged --worktree`는 둘 다.
- `--source=<커밋>`으로 다른 시점의 파일을 가져온다(예: `git restore --source master~2 Makefile`). 소스에 없는 추적 파일은 **삭제**되어 소스와 맞춰진다(기본 non-overlay; `--overlay`면 삭제 안 함).
- 자주 쓰는 예: `git restore hello.c`(저장 안 한 변경 폐기), `git restore --staged hello.c`(스테이징 취소), `git restore --source=HEAD --staged --worktree hello.c`(둘 다 HEAD로).
- 옵션: `-p`(조각별 선택), `--ours/--theirs`(충돌 파일), `-m`(병합 충돌 재생성), `--recurse-submodules`.
- **주의**: 작업 폴더 복원은 로컬 수정을 덮어쓴다. 문서 페이지에 별도 경고 절은 없지만 동작상 저장하지 않은 변경은 사라질 수 있으므로 `git status`·`git diff`로 확인하고, 필요하면 stash·스테이징 후 실행하거나 `-p`로 검토한다. 에이전트가 `git restore .`를 쓰기 전에 사람 확인이 필요한 이유다([파괴적 명령 가드](#destructive-command-guard)).

## 그림으로 보기
```mermaid
flowchart LR
  H["HEAD"] -->|"restore --staged"| I["인덱스"]
  I -->|"restore (기본)"| W["작업 폴더"]
  H -->|"restore --source=HEAD -S -W"| W
```

## 예시
```bash
git restore hello.c              # 저장 안 한 변경 폐기
git restore --staged hello.c     # 스테이징 취소
git restore --source=HEAD~2 app.js
```

## 헷갈리는 것과 비교
| 명령 | 역할 |
|---|---|
| git restore | 파일 내용 되돌리기 |
| [git switch](#git-switch-vs-checkout) | 브랜치 전환 |
| git reset | 브랜치 포인터·인덱스 이동 |
| git revert | 되돌리는 새 커밋 생성 |

## 더 읽을거리
- [git-restore (Git 문서)](https://git-scm.com/docs/git-restore) — 옵션과 예제.
