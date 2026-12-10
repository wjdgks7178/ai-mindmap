# 병합 커밋 방식

> GitHub의 기본 병합 방식은 **브랜치의 모든 커밋을 가져오고 병합 커밋을 추가**(`--no-ff`)하는 것이다. 전체 브랜치 이력이 보존된다.

## 쉽게 말하면
가지를 줄기에 접붙이며 가지의 모든 마디를 남기고 접합 자국을 추가하는 것이다.

## 자세히
(GitHub 병합 방법 문서 직접 확인.)
- **Merge commit**(기본): 기능 브랜치의 모든 커밋과 병합 커밋을 base에 추가, `--no-ff` 방식. 전체 이력 보존.
- 보호된 브랜치에서 **선형 이력**을 강제하면 병합 커밋이 막힌다.
- 비교: Squash and merge(커밋을 하나로, 이력이 깔끔), Rebase and merge(커밋을 하나씩 얹어 선형, 새 SHA).
- 서버의 "no-ff"는 로컬 [--no-ff 병합](#no-ff-merge)과 같은 개념이다.

## 그림으로 보기
```mermaid
gitGraph
  commit
  branch feature
  commit
  commit
  checkout main
  merge feature
```

## 예시
큰 기능 개발에서 커밋 단위 이력을 보존하고 싶을 때 선택.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 병합 커밋 | 이력 보존, 복잡 |
| squash | 이력 단순, 작성자 정보 손실 |
| rebase | 선형, SHA 변경 |

## 더 읽을거리
- [GitHub Docs: About merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github) — 직접 읽음.
