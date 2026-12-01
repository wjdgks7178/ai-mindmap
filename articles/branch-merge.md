# 브랜치와 병합

> 브랜치는 코드의 평행 작업 줄기이고, 병합(merge)은 그 줄기를 본 줄기에 다시 합치는 일이다. 메인 코드를 건드리지 않고 안전하게 실험하게 해 준다.

## 쉽게 말하면
책을 편집할 때 원고 원본은 그대로 두고 복사본에 수정 표시를 해 보는 것과 같다. 마음에 들면 원본에 합치고(병합), 아니면 복사본을 버린다. AI에게 큰 수정을 시킬 때도 새 브랜치에서 하면 메인이 망가질 걱정이 없다.

## 자세히
(Pro Git "Basic Branching and Merging", 직접 확인 2026-12.)
- **만들고 이동**: `git checkout -b iss53`은 `git branch iss53` + `git checkout iss53`의 줄임말(새 방식은 `git switch -c iss53`, Git 2.23+). 브랜치를 바꾸면 작업 폴더가 그 브랜치의 마지막 커밋 상태로 바뀐다. 커밋하지 않은 변경이 충돌하면 전환이 거부되므로 먼저 커밋하거나 stash한다.
- **병합**: 합쳐지는 쪽(예: master)으로 이동한 뒤 `git merge iss53`. 
- **Fast-forward**: 대상 브랜치에 새 커밋이 없으면 포인터만 앞으로 옮긴다(합칠 갈라진 작업이 없으므로).
- **병합 커밋**: 두 브랜치가 갈라졌다면 두 끝점과 공통 조상으로 **3-way 병합**을 하고 부모가 둘인 새 커밋을 만든다.
- **충돌**: 양쪽이 같은 파일의 같은 부분을 바꾸면 `CONFLICT (content)`로 자동 병합이 멈춘다. ① `git status`로 충돌 파일 확인 ② 파일을 열면 `<<<<<<< HEAD`(현재 브랜치)와 `=======` 아래(병합하려는 브랜치), `>>>>>>>` 표시가 있다. 한쪽을 택하거나 합치고 **표시 세 줄을 모두 지운다** ③ `git add 파일` ④ `git commit`. 그래픽 도구는 `git mergetool`.
- **정리**: 병합 후 `git branch -d iss53`으로 브랜치 삭제.
- **AI와 함께 쓸 때(이 지도의 제안)**: ① 에이전트 작업마다 별도 브랜치 ② 충돌은 AI에게 맡기더라도 **결과를 직접 읽고** 테스트로 확인 ③ 병합 전 [풀 리퀘스트](#pull-request)로 변경을 검토 ④ 마음에 안 들면 브랜치 통째로 버리면 되므로 안전([되돌리기](#git-undo)).

## 그림으로 보기
```mermaid
gitGraph
  commit id: "기존"
  branch feature
  checkout feature
  commit id: "새 기능 1"
  commit id: "새 기능 2"
  checkout main
  merge feature
  commit id: "이후 작업"
```
```mermaid
flowchart TD
  M["git merge feature"] --> Q{"같은 부분을 양쪽이 바꿨나?"}
  Q -->|"아니오"| OK["자동 병합 (fast-forward 또는 병합 커밋)"]
  Q -->|"예"| C["충돌: 표시 편집 → add → commit"]
```

## 예시
`git switch -c login-page`로 로그인 화면 작업을 하고 커밋한 뒤 `git switch main`, `git merge login-page`. 같은 헤더 파일을 다른 사람이 바꿨다면 충돌 표시가 나타나고, 두 변경을 합쳐 편집한 뒤 `git add`, `git commit`으로 마무리한다(예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 브랜치 | 독립 작업 줄기 |
| 병합(merge) | 갈래를 합침, 병합 커밋이 생길 수 있음 |
| Fast-forward | 포인터만 이동, 병합 커밋 없음 |
| [풀 리퀘스트](#pull-request) | 병합을 제안·검토하는 GitHub 절차 |

## 더 읽을거리
- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging) — 명령과 충돌 해결(직접 확인).
