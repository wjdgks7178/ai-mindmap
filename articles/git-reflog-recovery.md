# reflog로 복구하기

> Git이 브랜치·HEAD가 움직인 기록(reflog)을 로컬에 남겨 두는 덕분에, `reset --hard` 등으로 사라진 것처럼 보이는 커밋도 일정 기간 안에는 되찾을 수 있다. AI에게 코드를 맡길 때 가장 든든한 안전망이다.

## 쉽게 말하면
Git 로그가 "지금 가지가 가리키는 길"이라면 reflog는 내가 "어디에 서 있었는지의 발자국 일기"다. 길을 잘못 들어 되돌아와도 일기에는 직전 위치가 남아 있어서 거기로 돌아갈 수 있다.

## 자세히
(Git 공식 문서 git-reflog 직접 확인 2026-12, 그리고 임시 저장소에서 아래 명령을 직접 실행해 결과를 확인했다.)
- **무엇을 기록하나**: 로컬 저장소에서 브랜치 끝이나 다른 참조가 갱신된 시점. `HEAD`의 reflog는 브랜치 전환도 남긴다. 원격 저장소로 공유되지 않는 **내 컴퓨터만의 기록**이다.
- **참조 문법**: `HEAD@{2}`는 "HEAD가 두 번 전에 있던 곳", `master@{one.week.ago}`는 "일주일 전 master가 가리키던 곳".
- **보기**: `git reflog`(= `git reflog show HEAD`), `git reflog show <브랜치>`, `git reflog list`. 내부적으로 `git log -g --abbrev-commit --pretty=oneline`의 별칭이다.
- **직접 해 본 복구(임시 저장소, 커밋 3개)**:
  1. 실수: `git reset --hard HEAD~2` → `git log`에는 c1만 남음.
  2. `git reflog`에 `HEAD@{1}: commit: c3`, `HEAD@{2}: commit: c2` 등이 그대로 보임.
  3. 복구: `git reset --hard 'HEAD@{1}'` → c3·c2·c1이 모두 돌아옴. (`HEAD@{n}`의 중괄호는 셸 해석을 피하려고 따옴표로 감쌌다.) 안전하게 하려면 `git branch rescue <해시>`로 새 브랜치를 만들어 둔다.
- **보존 기간(문서 기본값)**: `gc.reflogExpire` 90일(도달 가능한 항목), `gc.reflogExpireUnreachable` 30일(현재 브랜치에서 닿지 않는 항목). 보통 `git gc`가 정리한다. 직접 `git reflog expire --expire=all`을 하면 복구 단서가 사라지니 주의한다.
- **한계**: 커밋된 적 없는 변경(작업 디렉터리의 저장 안 한 수정)은 reflog에 없다. 그래서 [AI 수정 전 커밋 습관](#commit-before-ai-edit)이 필요하다. 다른 컴퓨터·새로 clone한 저장소에는 reflog가 없다.

## 그림으로 보기
```mermaid
flowchart LR
  A["c1 → c2 → c3"] -->|"reset --hard HEAD~2"| B["c1만 보임"]
  B --> R["git reflog: c3의 해시가 남아 있음"]
  R -->|"reset --hard 'HEAD@{1}'"| C["c1 → c2 → c3 복구"]
```
```mermaid
flowchart TD
  X["커밋한 변경"] --> Y["reflog에 남음: 복구 가능"]
  Z["커밋 안 한 변경"] --> W["reflog에 없음: 복구 어려움"]
```

## 예시
AI 에이전트가 정리한다며 `git reset --hard origin/main`을 실행해 어제의 작업 커밋 세 개가 사라졌다. `git reflog`에서 reset 직전 항목의 해시를 찾아 `git branch rescue <해시>`로 되살린 뒤 내용을 확인하고 병합했다(가상 사례, 명령은 직접 실행해 확인한 형태).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| reflog | 내 로컬의 참조 이동 기록 |
| git log | 현재 브랜치의 커밋 이력 |
| [git stash](#git-stash) | 저장 안 한 변경을 따로 치워 둠 |
| 원격 저장소 | reflog를 공유하지 않음 |

## 더 읽을거리
- [git-reflog 문서](https://git-scm.com/docs/git-reflog) — 기록 대상·문법·만료 기본값(직접 확인, 1차 출처).
