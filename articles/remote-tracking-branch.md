# 원격 추적 브랜치

> `origin/main`처럼 **원격 저장소 브랜치의 마지막으로 확인한 위치를 기억하는 읽기 전용 로컬 참조**. 직접 수정할 수 없고 `git fetch`·`pull` 때만 움직인다.

## 쉽게 말하면
서버에 있는 게시판의 "마지막으로 본 화면 캡처"다. 서버가 그 사이 바뀌었어도 내 캡처는 새로 고침(fetch)하기 전까지 옛 상태 그대로다.

## 자세히
(Pro Git "Remote Branches", 2026-12-16 확인.)
- 형식 `<remote>/<branch>`. 책의 표현: "마지막으로 연결했을 때 원격 브랜치가 어디 있었는지 상기시키는 책갈피". "로컬 참조라 직접 옮길 수 없고, 네트워크 통신 때 Git이 옮겨 준다."
- 갱신 시점: `git fetch`, `git pull` 같은 **네트워크 작업**. 그 사이에는 누군가 서버에 푸시해도 `origin/main`은 그대로.
- **추적 브랜치/업스트림**: 원격 브랜치와 직접 관계가 있는 로컬 브랜치. 연결된 원격 브랜치가 upstream. `git checkout --track origin/serverfix`, 이름이 겹치는 원격 브랜치가 하나면 `git checkout serverfix`로도 자동 생성. 기존 브랜치의 upstream은 `git branch -u origin/serverfix`로 설정. `@{u}`는 upstream의 약칭.
- 확인: `git branch -vv`로 앞섬/뒤처짐(ahead/behind) 표시. 숫자는 **마지막 fetch 시점 기준**이라 최신이 필요하면 `git fetch --all; git branch -vv`.
- **fetch vs pull**: fetch는 작업 폴더를 건드리지 않고 원격 추적 브랜치만 갱신하고, pull은 대개 fetch 후 merge.
- 로컬 브랜치는 자동 동기화되지 않아 `git push origin serverfix`로 명시적으로 게시한다. `origin`은 clone이 붙이는 기본 이름일 뿐 특별하지 않다.
- 에이전트 사용 팁(제안): 작업 전 `git fetch` 후 `origin/main`과 비교해 최신 여부를 판단한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["서버 main"] -->|"git fetch"| R["origin/main<br/>원격 추적 브랜치"]
  R -->|"git merge"| L["로컬 main"]
  L -->|"git push"| S
```

## 예시
```bash
git fetch origin
git branch -vv         # main [origin/main: behind 2]
git merge origin/main
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 로컬 브랜치 | 내가 커밋하는 브랜치 |
| 원격 추적 브랜치 | 원격 상태의 로컬 사본, 읽기 전용 |
| upstream | 추적 브랜치가 연결된 원격 브랜치 |

## 더 읽을거리
- [Pro Git — Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches) — 추적·fetch·pull.
