# --ff-only 병합

> **빨리감기로만 병합**하고 불가능하면 거부하는 옵션. 우연한 병합 커밋을 막는다. `merge.ff = only`로 기본 설정할 수 있다.

## 쉽게 말하면
앞으로만 가는 일방통행 문이다. 갈라진 이력은 들어올 수 없다.

## 자세히
(git-merge 매뉴얼 직접 확인.)
```bash
git merge --ff-only topic
```
- 현재 브랜치 끝이 대상의 조상일 때만 포인터를 앞으로 이동한다. 아니면 비정상 종료 코드로 거부.
- 용도: main을 선형 이력으로 유지, 자동화 스크립트에서 의도치 않은 병합 커밋 방지.
- 거부되면 먼저 [rebase](#linear-history)하거나 병합 방식을 바꾼다.

## 그림으로 보기
```mermaid
flowchart TD
  A["merge --ff-only"] --> B{"fast-forward 가능?"}
  B -->|예| C["브랜치 포인터 이동"]
  B -->|아니오| D["오류로 거부"]
```

## 예시
CI에서 `git merge --ff-only origin/main`으로 갈라짐을 감지.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| --ff-only | 불가능하면 실패 |
| --no-ff | 항상 병합 커밋 |

## 더 읽을거리
- [Git: git-merge](https://git-scm.com/docs/git-merge) — 직접 읽음.
