# --no-ff 병합

> 빨리감기(fast-forward)가 가능해도 **일부러 병합 커밋을 만들어** 토픽 브랜치가 병합됐다는 기록을 남기는 옵션.

## 쉽게 말하면
새 가지가 줄기에 합쳐졌다는 "접합 자국"을 남기는 것이다. 자국이 있으면 나중에 어디서 합쳤는지 보인다.

## 자세히
(git-merge 매뉴얼 직접 확인.)
```bash
git merge --no-ff topic
```
- fast-forward 가능해도 병합 커밋을 생성해 토픽 브랜치가 있었다는 이력을 남긴다.
- 병합을 멈추고 확인하려면 `--no-ff --no-commit`을 함께 쓴다. 단독 `--no-commit`은 fast-forward를 막지 못한다(fast-forward에는 멈출 커밋이 없기 때문).
- 대비: 기본 `--ff`, 선형 이력을 원하면 [ff-only](#ff-only-merge).

## 그림으로 보기
```mermaid
gitGraph
  commit
  branch topic
  commit
  commit
  checkout main
  merge topic
```

## 예시
기능 브랜치를 병합할 때 PR 단위가 이력에 남도록 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| --ff | 포인터만 이동, 병합 커밋 없음 |
| --no-ff | 항상 병합 커밋 |

## 더 읽을거리
- [Git: git-merge](https://git-scm.com/docs/git-merge) — 직접 읽음.
