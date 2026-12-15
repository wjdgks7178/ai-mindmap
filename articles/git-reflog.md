# git reflog

> `git reflog`는 **로컬 저장소에서 브랜치 끝(HEAD 포함)이 어디로 움직였는지의 기록**을 보여 주는 명령이다. `reset --hard`나 브랜치 삭제로 "사라진" 커밋도 이 기록으로 되찾을 수 있다.

## 쉽게 말하면
브라우저의 "방문 기록"이 최근에 어디를 다녀왔는지 보여 주듯, reflog는 내 로컬 Git이 "최근에 HEAD를 어디에 뒀는지"를 보여 준다. 실수로 되돌려 버려도 방문 기록에서 그 시점을 찾아 다시 갈 수 있다.

## 자세히
git-scm.com의 `git-reflog` 문서를 직접 열어 확인했다.
- **기록 대상**: 로컬 저장소에서 브랜치와 다른 참조의 끝이 갱신된 시점. HEAD의 reflog는 브랜치 전환도 기록한다. 기본 하위 명령 `show`는 `git log -g --abbrev-commit --pretty=oneline`의 별칭이다.
- **보존 기간(기본값)**: 현재 브랜치 끝에서 도달 가능한 항목은 **90일**(`gc.reflogExpire`), 도달 불가능한 항목은 **30일**(`gc.reflogExpireUnreachable`). `--expire=all`은 나이에 상관없이 정리, `--expire=never`는 도달 가능한 항목의 정리를 끈다.
- **참조 문법**: `HEAD@{2}`는 HEAD가 두 번 전에 있던 곳, `master@{one.week.ago}`는 이 로컬 저장소에서 일주일 전 master가 가리키던 곳.
- **로컬 전용**: reflog는 **푸시·페치되지 않는다.** 원격 저장소나 다른 사람의 복제본에서 이력을 복구하는 데는 쓸 수 없다.
- **정리**: `git reflog expire`는 오래된 항목을 지우지만 문서는 보통 최종 사용자가 직접 쓰지 않고 `git gc`를 쓴다고 한다. `--dry-run`으로 미리 볼 수 있다.
- **복구 예**(문서에는 없는 표준 사용법):
  ```sh
  git reflog                         # 최근 HEAD 이동 목록
  git branch recovered HEAD@{2}      # 그 시점에 새 브랜치 생성(안전)
  git reset --hard HEAD@{2}          # 현재 브랜치를 되돌림(로컬 변경 폐기 주의)
  ```
- **AI 코딩과의 관계**: 에이전트가 파일을 대량 수정·삭제한 뒤 `reset --hard`로 돌렸는데 되돌린 쪽이 틀렸다면 reflog로 직전 상태를 찾는다. 커밋하지 않은 변경은 reflog에 없으므로 [AI 작업 전 커밋](#commit-before-ai)이 먼저다.
- 한계: 커밋된 적이 없는 작업 트리 변경, 90일·30일이 지나 정리된 항목은 복구할 수 없다.

## 그림으로 보기
```mermaid
flowchart LR
  C1["커밋 A"] --> C2["커밋 B"] --> C3["커밋 C"]
  C3 -->|"git reset --hard A"| H["HEAD = A"]
  R["git reflog: B·C 위치 기록"] -.-> C3
  R --> N["git branch recovered C로 복구"]
```
```mermaid
flowchart TD
  L["reflog 범위"] --> Y["로컬 저장소의 참조 이동"]
  L --> X["원격·다른 복제본: 없음"]
  L --> Z["미커밋 변경: 없음"]
```

## 예시
```sh
$ git reflog
a1b2c3d HEAD@{0}: reset: moving to HEAD~2
9f8e7d6 HEAD@{1}: commit: AI가 만든 로그인 기능
...
$ git branch rescue 9f8e7d6    # 사라진 커밋을 새 브랜치로 살림
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `git log` | 현재 브랜치의 커밋 이력 |
| `git reflog` | 참조(HEAD 등)가 움직인 로컬 기록 |
| `git revert` | 되돌리는 새 커밋을 만듦 |
| `git reset` | 브랜치를 이동. reflog로 복구 가능 |

## 더 읽을거리
- [git-reflog (Git 공식 문서)](https://git-scm.com/docs/git-reflog) — 보존 기간·문법.
