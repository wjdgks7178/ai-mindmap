# 3-way 병합

> 두 브랜치 끝과 **공통 조상(merge base)** 세 지점을 비교해 병합하는 Git의 기본 병합 방식. 결과는 부모가 둘인 병합 커밋이다.

## 쉽게 말하면
원본 문서 한 장과 두 사람이 각자 고친 두 장을 놓고, 각자 무엇을 바꿨는지 원본 대비로 비교해 합치는 것이다.

## 자세히
(git-merge 매뉴얼 직접 확인.)
- `git merge topic`은 topic이 분기한 지점(merge base, 예에서 `E`) 이후의 변경을 현재 브랜치 위에 재적용하고 **부모가 둘인 새 커밋**(`H`)으로 기록한다.
- 공통 조상은 `git merge-base master topic`으로 찾는다.
- 조상 대비 한쪽만 바꾼 줄은 자동 해결되고, 양쪽이 같은 부분을 다르게 바꾸면 [충돌](#conflict-markers)이 난다.
- 현재 끝이 대상의 조상이면 병합 커밋 없이 포인터만 이동한다(fast-forward).

## 그림으로 보기
```mermaid
gitGraph
  commit id: "E"
  branch topic
  commit id: "A"
  commit id: "B"
  commit id: "C"
  checkout main
  commit id: "F"
  commit id: "G"
  merge topic id: "H"
```

## 예시
두 사람이 같은 파일의 다른 부분을 고쳤다면 3-way 병합이 자동으로 합친다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 2-way 비교 | 두 버전만 비교, 누가 바꿨는지 불명확 |
| 3-way | 원본 대비 변경을 구분 |

## 더 읽을거리
- [Git: git-merge](https://git-scm.com/docs/git-merge) — 직접 읽음.
