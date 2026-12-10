# switch --merge와 --discard-changes

> `git switch`는 로컬 변경을 잃을 것 같으면 **기본적으로 전환을 거부**한다. `--merge`는 변경을 가져가고, `--discard-changes`는 버리고 전환한다.

## 쉽게 말하면
이사 갈 때 짐이 새 집에 안 맞으면 멈추는 것이 기본이다. 짐을 가져가려면(--merge) 임시 보관 후 풀고, 버리려면(--discard-changes) 짐을 비운다.

## 자세히
(git-switch 매뉴얼 직접 확인.)
- 기본: 로컬 변경이 사라질 전환은 중단(`error: You have local changes ... not switching branches.`).
- `-m / --merge`: 충돌하는 로컬 변경을 stash해 전환한 뒤 재적용(`Applied autostash.`). 재적용 중 충돌하면 항목이 stash 목록에 남는다. 해결 후 `git stash drop`.
- `--discard-changes`(`-f / --force`): 인덱스·작업 트리가 HEAD와 달라도 진행하고 대상에 맞춰 복원한다. **로컬 변경을 버린다.**
- `--conflict=<style>`: `--merge`처럼 동작하며 충돌 표시 스타일(`merge`, `diff3`, `zdiff3`)을 지정한다.
- 에이전트가 브랜치를 오갈 때 `--discard-changes`는 작업 손실 위험이 크므로 승인 없이 쓰지 않는다.

## 그림으로 보기
```mermaid
flowchart TD
  S["switch 시도"] --> L{"로컬 변경 충돌?"}
  L -->|예, 기본| X["전환 거부"]
  L -->|--merge| M["stash→전환→재적용"]
  L -->|--discard-changes| D["변경 버리고 전환"]
```

## 예시
`git switch -m feature` : 작업 중이던 변경을 들고 다른 브랜치로 이동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| --merge | 변경 유지 |
| --discard-changes | 변경 폐기 |

## 더 읽을거리
- [Git: git-switch](https://git-scm.com/docs/git-switch) — 직접 읽음.
