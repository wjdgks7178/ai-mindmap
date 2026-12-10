# Rebase and merge

> PR의 커밋을 **하나씩 base 브랜치에 얹어** 병합 커밋 없이 선형 이력을 만드는 방식. GitHub에서는 커밋 SHA와 committer 정보가 바뀐다.

## 쉽게 말하면
줄 선 사람들을 하나씩 앞줄 끝에 이어 붙이는 것이다. 번호표(SHA)는 새로 발급된다.

## 자세히
(GitHub 병합 방법 문서 직접 확인.)
- 각 커밋을 개별적으로 base에 추가하고 병합 커밋은 없다. 선형 이력이 되지만 base 이력을 **새 커밋으로 다시 쓴다**.
- GitHub은 committer 정보를 갱신하고 **새 SHA**를 만든다(로컬 `git rebase`와 다름).
- 주의: 기여자가 로컬에서 rebase·충돌 해결·force push를 해야 할 수 있고(남의 작업을 덮어쓰지 않게 조심), 서명 검증이 안 된 커밋이 추가된다(GitHub이 대신 서명할 수 없음 → 로컬에서 rebase 후 푸시 제안). 처음부터 비어 있는 커밋은 제외된다.

## 그림으로 보기
```mermaid
flowchart LR
  P["PR 커밋 a b c"] --> R["base 위에 a' b' c'"]
  R --> L["선형 이력, 새 SHA"]
```

## 예시
커밋을 잘 정리한 소규모 PR에 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| rebase and merge | 커밋 개별 유지·선형 |
| squash | 하나로 합침 |

## 더 읽을거리
- [GitHub Docs: About merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github) — 직접 읽음.
