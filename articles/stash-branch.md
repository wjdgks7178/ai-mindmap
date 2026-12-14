# stash branch

> `git stash branch <새브랜치>`는 stash를 **처음 만들었던 커밋**에서 새 브랜치를 만들고 그 위에 stash를 적용한다. 그 뒤로 브랜치가 많이 바뀌어 `stash pop`이 충돌할 때 안전하게 되살리는 방법이다.

## 쉽게 말하면
옛날에 쓰던 메모를 지금 문서에 끼워 넣으려니 맞지 않는다. 그럴 땐 메모를 쓰던 시점의 문서 사본을 다시 꺼내 그 위에 메모를 붙인다. 두 문서를 나중에 합치는 일은 별개의 문제로 둔다.

## 자세히
(Git 공식 문서 git-stash를 2026-12-14에 읽었다.)
- **문서의 설명**: `git stash branch <branchname> [<stash>]`는 stash가 **원래 만들어진 커밋**에서 시작하는 새 브랜치를 만들고 체크아웃한 뒤, stash에 기록된 변경을 새 작업 트리와 인덱스에 적용한다. 성공하고 stash가 `stash@{<번호>}` 형태이면 **자동으로 stash를 삭제**한다.
- **언제 쓰나(문서)**: 브랜치가 많이 바뀌어 `git stash apply`가 충돌할 때 유용하다. stash가 만들어진 그 커밋 위에 다시 적용하므로 충돌이 생기지 않는다.
- **충돌 시**: `apply`·`pop`과 같이 `branch`도 충돌이 나면 종료 코드 1이고 stash 항목이 남는다(문서).
- **흐름(이 지도의 정리)**
  1. `git stash list`로 항목 번호 확인.
  2. `git stash branch rescue/idea stash@{1}` 실행.
  3. 새 브랜치에서 변경을 확인하고 필요하면 커밋.
  4. 원래 브랜치로 `merge` 또는 `rebase`/`cherry-pick`으로 합치며 충돌을 평소처럼 해결.
- **장점**: "stash를 되살리는 일"과 "최신 코드와 합치는 일"을 분리해, 충돌 부담을 단계별로 나눈다.
- **AI 작업 맥락**: AI가 대규모 수정을 한 뒤라 stash를 pop하기 부담스러울 때 안전한 우회로다.

## 그림으로 보기
```mermaid
flowchart TD
  C1["커밋 A (stash 만든 시점)"] --> C2["커밋 B"] --> C3["커밋 C (현재 main)"]
  C1 --> S["stash"]
  S --> N["새 브랜치: A에서 시작해 stash 적용"]
  N --> M["main과 merge/rebase"]
```
```mermaid
flowchart LR
  P["stash pop 충돌"] --> B["stash branch"] --> OK["충돌 없이 되살림"]
```

## 예시
```bash
git stash list
git stash branch rescue/old-idea stash@{0}
git commit -am "restore old idea"
git switch main
git merge rescue/old-idea   # 충돌은 여기서 평소처럼 해결
```
- 교육 소재: "시간 여행해서 그때 그 상태에서 다시 시작한 뒤 합친다"는 버전 관리 사고방식.

## 헷갈리는 것과 비교
| 명령 | 특징 |
|---|---|
| `stash pop` | 현재 브랜치 위에 적용. 충돌 가능 |
| `stash branch` | 원래 커밋에서 새 브랜치로 적용. 충돌 회피 |
| `branch` + `cherry-pick` | 커밋 단위 이동. stash는 커밋이 아니라 별개 구조 |

## 더 읽을거리
- [git-stash (Git 공식)](https://git-scm.com/docs/git-stash) — `stash branch` 설명(직접 읽음).
