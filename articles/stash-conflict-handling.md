# stash pop 충돌 처리

> `git stash pop`이 충돌로 실패하면 **stash 항목이 삭제되지 않고 그대로 남는다.** 충돌을 손으로 해결한 뒤 `git stash drop`으로 직접 지워야 한다.

## 쉽게 말하면
서랍에서 꺼낸 서류를 책상에 펼치려는데 책상 위 서류와 겹쳐 내용이 충돌했다. 서랍의 원본은 그대로 두고, 책상에서 두 내용을 합친 뒤 서랍 원본을 버릴지 직접 결정하라는 방식이다. 안전장치다.

## 자세히
(Git 공식 문서 git-stash를 2026-12-14에 읽었다.)
- **문서의 설명**: 상태를 적용하다 충돌이 나면 **stash 목록에서 제거되지 않는다.** 충돌을 손으로 해결한 뒤 `git stash drop`을 직접 호출해야 한다.
- **종료 코드(문서)**: `apply`, `pop`, `branch`는 적용 결과 충돌이 나면 상태 코드 1로 끝나며 stash 항목은 그대로 남는다.
- **해결 순서(이 지도의 정리)**
  1. `git status`로 충돌 파일(both modified)을 확인한다.
  2. 파일의 충돌 표시(`<<<<<<<`, `=======`, `>>>>>>>`)를 편집해 최종 내용을 정하고 `git add`로 해결 표시.
  3. 변경이 의도대로인지 `git diff --staged`로 확인.
  4. 문제없으면 `git stash drop`으로 해당 항목 삭제(`git stash list`로 어떤 항목인지 먼저 확인).
  5. 해결이 어렵다면 `git stash branch <새브랜치>`로 원래 커밋에서 따로 적용([stash branch](#stash-branch)).
- **되돌리기**: 충돌 중 포기하려면 작업 트리 변경을 되돌린 뒤 stash는 그대로 두어 다시 시도할 수 있다(stash가 남아 있으므로 데이터 손실은 없다).
- **주의(해석)**: `git stash pop`을 반복하면 같은 항목이 중복 적용될 수 있으니 상태를 확인한다. 중요한 stash는 `drop` 전에 커밋이나 브랜치로 보존하는 편이 안전하다.

## 그림으로 보기
```mermaid
flowchart TD
  P["git stash pop"] --> C{"충돌?"}
  C -- "아니오" --> D["적용 후 stash 삭제"]
  C -- "예" --> K["stash 유지, 종료 코드 1"]
  K --> R["수동 해결 + git add"]
  R --> X["git stash drop"]
```
```mermaid
flowchart LR
  A["충돌 해결 어려움"] --> B["git stash branch 새브랜치"] --> C["원래 커밋에서 적용"]
```

## 예시
```bash
git stash pop
# CONFLICT (content): Merge conflict in app.py
git status
# app.py 편집 → git add app.py
git stash list
git stash drop stash@{0}
```
- 업무: AI가 고친 파일과 내가 stash해 둔 변경이 같은 줄을 건드릴 때.
- 교육 소재: "실패해도 원본을 지우지 않는 안전한 설계"의 예.

## 헷갈리는 것과 비교
| 명령 | 충돌 시 |
|---|---|
| `stash pop` | 적용 시도, 성공하면 항목 삭제, 충돌이면 유지 |
| `stash apply` | 적용만 하고 항목은 항상 유지 |
| `stash drop` | 항목 삭제 |
| `stash branch` | 원래 커밋에서 적용해 충돌을 줄임 |

## 더 읽을거리
- [git-stash (Git 공식)](https://git-scm.com/docs/git-stash) — 충돌 시 stash 유지, 종료 코드(직접 읽음).
