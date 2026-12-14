# 브랜치와 병합

> 브랜치는 **원본을 건드리지 않고 따로 작업하는 갈래**이고, 병합(merge)은 그 갈래를 다시 합치는 일이다. AI에게 코드를 시킬 때 안전판이 된다.

## 쉽게 말하면
문서 원본을 복사해 "시도용 사본"에서 마음껏 고쳐 보고, 마음에 들면 원본에 합치고 아니면 사본을 버리는 것과 같다. 원본은 늘 안전하다.

## 자세히
Pro Git 3.2장을 확인했다.
- 만들고 이동: `git checkout -b iss53` (= `git branch iss53` + `git checkout iss53`). 브랜치에서 커밋하면 그 브랜치만 앞으로 나간다. 전환하면 작업 폴더가 그 브랜치의 마지막 커밋 상태로 바뀐다. 커밋하지 않은 변경이 충돌하면 전환이 거부된다(먼저 커밋하거나 stash).
- **fast-forward 병합**: 대상 브랜치에 새 커밋이 없을 때, 포인터만 앞으로 옮긴다. 병합 후 `git branch -d hotfix`로 정리.
- **3-way 병합**: 두 브랜치가 갈라졌으면 양쪽 끝과 공통 조상 세 스냅샷으로 합치고 **병합 커밋**(부모 2개)을 만든다.
- **충돌**: 두 브랜치가 같은 파일의 같은 부분을 고쳤을 때. `CONFLICT (content)`가 뜨고 파일에 `<<<<<<<`, `=======`, `>>>>>>>` 표시가 들어간다. 해결: 파일을 고쳐 표시를 모두 지우고 → `git add` → `git commit`. 시각 도구는 `git mergetool`.
- 요약 명령: `git checkout -b`, `git merge <branch>`, `git status`, `git branch -d`.

## 그림으로 보기
```mermaid
gitGraph
  commit
  commit
  branch feature
  checkout feature
  commit
  commit
  checkout main
  merge feature
```
```mermaid
flowchart TD
  M["merge 실행"] --> C{"같은 곳을 고쳤나"}
  C -->|"아니오"| OK["자동 병합"]
  C -->|"예"| X["충돌: 파일 편집 → add → commit"]
```

## 예시
```bash
git checkout -b ai-experiment   # AI에게 시킬 전용 브랜치
# AI 작업 후 마음에 들면
git checkout main && git merge ai-experiment
# 아니면
git checkout main && git branch -D ai-experiment
```
- 충돌 파일을 AI에게 보여 주며 "양쪽 의도를 살려 해결하고 표시를 지워 줘"라고 요청해도 되지만, 결과는 직접 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 브랜치 | 갈래 |
| 병합 | 갈래 합치기 |
| [풀 리퀘스트](#pull-request-basics) | 병합 전 검토 요청 |
| [git 기초](#git-github) | 상위 노드 |

## 더 읽을거리
- [Basic Branching and Merging (Pro Git)](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging) — 명령과 충돌 해결.
