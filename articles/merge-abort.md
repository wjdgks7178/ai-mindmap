# merge --abort

> 충돌이 난 병합을 **포기하고 병합 이전 상태로 되돌리는** 명령.

## 쉽게 말하면
공사 도중 설계 충돌이 나서 "일단 처음 상태로 돌려놓고 다시 계획하자"고 하는 것과 같다.

## 자세히
(git-merge 매뉴얼 직접 확인.)
```bash
git merge --abort
```
- 병합을 중단하고 병합 전 상태를 **복원하려고 시도**한다. autostash 항목이 있으면 작업 트리에 적용한다.
- `MERGE_HEAD`가 있을 때 `git reset --merge`와 대략 같다.
- 병합 시작 이후 수정한 커밋되지 않은 변경은 **완전히 복구되지 않을 수 있으므로** 병합 전에 커밋하거나 stash한다.
- 충돌을 고치려는 중이라면 abort 대신 [표지 해결](#conflict-markers) 후 계속한다.

## 그림으로 보기
```mermaid
flowchart TD
  M["병합 시작"] --> C{"충돌"}
  C -->|포기| A["merge --abort: 병합 전 상태"]
  C -->|해결| R["add → merge --continue"]
```

## 예시
AI가 만든 해결이 의심스러울 때 abort 후 사람이 직접 병합.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| abort | 병합 취소 |
| continue | 해결 후 병합 완료 |

## 더 읽을거리
- [Git: git-merge](https://git-scm.com/docs/git-merge) — 직접 읽음.
