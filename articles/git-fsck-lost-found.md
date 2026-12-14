# git fsck로 잃은 객체 찾기

> reflog에도 없는 잃어버린 커밋·파일은 `git fsck --lost-found`로 **저장소 안에 남아 있는 고아(dangling) 객체**를 찾아 `.git/lost-found/`에 꺼내 볼 수 있다. reflog 복구가 안 될 때 쓰는 마지막 수단이다.

## 쉽게 말하면
도서관 목록(reflog)에는 없지만 서고 구석에 아직 놓여 있는 책을 직접 훑어 찾는 것이다. 목록에 없으므로 찾기 어렵지만, 청소(gc)로 치워지기 전이라면 남아 있을 수 있다.

## 자세히
(Git 공식 문서 git-fsck를 2026-12-14에 읽었다.)
- **용어(문서)**
  - **unreachable(도달 불가)**: 어떤 트리·커밋에서도 직·간접으로 참조되지 않는 객체(`--unreachable`).
  - **dangling(고아)**: 데이터베이스에는 있지만 **직접** 쓰이지 않는 객체. 기본 출력(`--dangling`)이다.
  - **missing**: 다른 객체가 참조하는데 데이터베이스에 없는 객체.
- **복구용 옵션(문서)**
  - `--lost-found`: dangling 객체를 `.git/lost-found/commit/`(커밋)과 `.git/lost-found/other/`(그 외)에 쓴다. blob은 객체 이름이 아니라 **파일 내용**이 기록된다.
  - `--no-reflogs`: reflog에만 남은 커밋을 도달 가능으로 치지 않는다. 한때 ref에 있었으나 지금은 없고 reflog에만 있는 커밋을 찾는 용도다.
  - `--unreachable`: 어떤 헤드에서도 도달할 수 없는 객체를 출력.
- **전형적 복구 절차(문서의 예)**
  ```bash
  git fsck --lost-found
  ls .git/lost-found/commit/
  git show <sha>                       # 후보 커밋 확인
  git branch recovered-work <sha>      # 찾았다면 브랜치로 보존
  git fsck --unreachable --no-reflogs  # reflog에만 남은 커밋 찾기
  ```
- **한계(문서)**: fsck는 손상된 객체를 고치지 못한다. 백업이나 다른 클론에서 객체를 복사해야 한다. 이 문서는 `git gc`를 다루지 않으며, 일반적으로 gc는 만료된 도달 불가 객체를 삭제할 수 있으니 복구가 필요하면 **gc가 돌기 전에** 먼저 실행하는 것이 좋다(문서 밖 일반 지식).
- **사용 순서(해석)**: ① reflog에서 찾기 → ② 안 되면 `fsck --lost-found` → ③ 후보를 `git show`로 확인 → ④ 브랜치로 보존. 커밋 메시지가 사라지는 일은 없지만 후보가 많을 수 있다(스테이징만 하고 커밋 안 한 파일은 blob으로만 나타남).

## 그림으로 보기
```mermaid
flowchart TD
  A["커밋을 잃음"] --> B{"reflog에 있나?"}
  B -- "예" --> C["reflog로 구조"]
  B -- "아니오" --> D["git fsck --lost-found"]
  D --> E[".git/lost-found/commit/"]
  E --> F["git show 확인"]
  F --> G["git branch recovered sha"]
```
```mermaid
flowchart LR
  X["dangling"] --> X1["직접 쓰이지 않는 객체"]
  Y["unreachable"] --> Y1["어디서도 참조되지 않는 객체"]
```

## 예시
- `git add`만 하고 커밋 전에 `git reset --hard`로 날린 파일: 내용이 blob으로 남아 `.git/lost-found/other/`에 파일 내용이 기록될 수 있다.
- 교육 소재: "삭제"가 곧바로 지우는 것이 아니라 청소 전까지 남는 구조의 이해.

## 헷갈리는 것과 비교
| 도구 | 용도 |
|---|---|
| `git reflog` | ref 이동 기록에서 찾기. 먼저 시도 |
| `git fsck --lost-found` | reflog에도 없는 고아 객체 탐색 |
| `git gc` | 만료된 도달 불가 객체 삭제 |
| [reflog 보존 기간](#reflog-expiry) | 기록이 남아 있는 기간 |

## 더 읽을거리
- [git-fsck (Git 공식)](https://git-scm.com/docs/git-fsck) — dangling·unreachable, --lost-found, 복구 절차(직접 읽음).
