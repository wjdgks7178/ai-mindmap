# squash 후 브랜치 재사용

> squash 병합한 뒤 **같은 head 브랜치를 계속 쓰면** 이미 squash된 커밋이 다시 나타나고 충돌이 반복될 수 있다.

## 쉽게 말하면
이미 한 상자로 합쳐 포장한 물건들을 원래 낱개 상태로 다시 보내면 양쪽 장부가 서로 안 맞는 것과 같다.

## 자세히
(GitHub 병합 방법 문서 직접 확인.)
- squash는 PR의 커밋을 하나로 합쳐 fast-forward 방식으로 병합한다. **원래 SHA가 사라진다.**
- 경고: squash 후에도 head 브랜치에서 계속 작업해 같은 브랜치 사이에 새 PR을 열면 **이미 squash된 커밋이 다시 나타나** 반복 충돌이 생길 수 있다.
- 원래 SHA에 의존하는 도구(예: `git rerere`)의 효과도 떨어진다.
- 그래서 squash 후에는 브랜치를 삭제하고 새 브랜치로 시작하는 관행이 좋다(일반 권고).
- 또한 개별 커밋의 작성자·시점 정보가 사라진다.

## 그림으로 보기
```mermaid
flowchart TD
  S["squash 병합"] --> B["원래 브랜치 계속 사용"]
  B --> P["새 PR: 이미 squash된 커밋 재등장"]
  P --> C["반복 충돌"]
```

## 예시
기능 브랜치는 병합 후 삭제하고 다음 작업은 main에서 새 브랜치로.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| squash 후 재사용 | 충돌 반복 |
| 새 브랜치 | 깨끗한 시작 |

## 더 읽을거리
- [GitHub Docs: About merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github) — 직접 읽음.
