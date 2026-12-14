# stash -u와 -a

> `git stash`는 기본으로 **추적 중인 파일의 변경**만 치운다. 새로 만든(untracked) 파일까지 치우려면 `-u`, `.gitignore`로 무시된 파일까지 모두 치우려면 `-a`를 붙인다.

## 쉽게 말하면
책상 정리를 할 때 "이미 서랍에 있던 서류의 수정본만" 치울지(기본), "책상 위에 새로 올려 둔 메모까지" 치울지(`-u`), "휴지통 옆 잡동사니까지" 전부 치울지(`-a`) 정하는 옵션이다.

## 자세히
(Git 공식 문서 git-stash를 2026-12-14에 읽었다.)
- **기본 동작**: 추적 중인 파일의 수정 사항을 stash에 넣고 작업 트리를 HEAD 상태로 되돌린다. 새 파일은 그대로 남는다.
- **`-u` / `--include-untracked`(문서)**: `push`·`save`와 쓰면 untracked 파일도 stash한 뒤 `git clean`으로 치운다. `show`와 쓰면 stash 항목에 든 untracked 파일을 diff에 보여 준다(`--only-untracked`는 `show`에서 그 파일만 표시).
- **`-a` / `--all`(문서)**: `push`·`save`에서만 유효. **무시된 파일(ignored)과 untracked 파일**을 모두 stash하고 `git clean`으로 치운다.
- **주의(해석)**: `-a`는 빌드 산출물·`node_modules`·`.env` 같은 무시 파일까지 치우므로 시간이 오래 걸리거나 환경이 깨질 수 있다. 정말 필요할 때만 쓴다.
- **AI 작업 맥락**: AI 에이전트가 새 파일을 만들어 놓은 상태에서 브랜치를 바꾸려면 `git stash -u`가 필요한 경우가 많다. 다만 에이전트가 쓰는 임시 파일은 되돌릴 수 없는 삭제가 아닌지 확인한다.
- **복원**: `git stash pop`으로 untracked 파일도 함께 복원된다(`-u`로 넣었다면).

## 그림으로 보기
```mermaid
flowchart TD
  W["작업 트리"] --> T["추적 파일 수정"]
  W --> U["새 파일 untracked"]
  W --> I["무시된 파일 ignored"]
  T -- "git stash" --> S["stash"]
  T -- "stash -u" --> S
  U -- "stash -u" --> S
  T -- "stash -a" --> S
  U -- "stash -a" --> S
  I -- "stash -a" --> S
```
```mermaid
flowchart LR
  A["기본"] --> A1["추적 파일만"]
  B["-u"] --> B1["+ 새 파일"]
  C["-a"] --> C1["+ 무시된 파일까지"]
```

## 예시
```bash
git stash push -u -m "wip: new components"
git switch main
# ... 다른 일 ...
git switch feature
git stash pop
```
- 업무: 새 컴포넌트 파일을 만든 채 급한 버그 수정으로 브랜치를 옮길 때.
- 교육 소재: "내 변경이 어디에 있는지" 추적 파일·새 파일·무시 파일의 세 범주 이해.

## 헷갈리는 것과 비교
| 옵션 | 치우는 것 |
|---|---|
| (없음) | 추적 파일의 변경만 |
| `-u` | + untracked 파일 |
| `-a` | + untracked + ignored 파일 |
| `-k`(`--keep-index`) | 스테이징한 변경은 그대로 둠 |

## 더 읽을거리
- [git-stash (Git 공식)](https://git-scm.com/docs/git-stash) — `-u`, `-a`, `--only-untracked` 설명(직접 읽음).
