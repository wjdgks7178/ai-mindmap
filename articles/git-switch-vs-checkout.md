# switch와 checkout

> `git checkout`은 브랜치 전환, 새 브랜치 만들기, 파일 되돌리기를 모두 하던 하나의 명령이다. 이 역할이 혼란스러워 Git 2.23(2019)부터 브랜치는 `git switch`, 파일 복원은 `git restore`로 나뉘었다. `checkout`도 여전히 동작한다.

## 쉽게 말하면
한 가지 리모컨 버튼이 채널도 바꾸고 볼륨도 바꾸고 전원도 끄면 실수하기 쉽다. 그래서 채널 버튼(switch)과 되돌리기 버튼(restore)을 따로 만들었다. 옛 리모컨(checkout)도 계속 쓸 수 있다.

## 자세히
(Git 공식 문서 git-switch 직접 확인 2026-12. 문서는 도입 이유를 설명하지 않으며, 역할 분리 배경은 일반 지식이다. 사용 중인 Git 2.43.0에서 두 명령을 직접 실행해 확인.)
- **`git switch`**: 브랜치를 바꾸면서 작업 트리와 인덱스를 맞춘다. 깨끗한 상태일 필요는 없지만 로컬 변경을 잃을 상황이면 중단하고, `--discard-changes`나 `--merge`를 줘야 진행한다. 2.23.0이 changelog 상 최초.
- **새 브랜치**: `git switch -c <이름> [시작점]`(만들고 전환, 실패하면 브랜치도 안 생김), `-C`는 이미 있으면 시작점으로 재설정. `git switch --detach <커밋>`은 브랜치 없이 커밋을 살펴보기(남길 가치가 있으면 `git switch -c`로 브랜치 생성). `git switch -`는 직전 브랜치로 되돌아간다.
- **변경 처리**: `-m`/`--merge`는 충돌하는 로컬 변경을 stash해 전환 후 다시 적용, `-f`/`--discard-changes`는 로컬 변경을 버린다. 원격에만 있는 같은 이름의 브랜치는 `--guess`(기본) 덕에 추적 브랜치로 만들어진다.
- **대응표**:
  | 하고 싶은 일 | 옛 방식 | 새 방식 |
  |---|---|---|
  | 브랜치 전환 | `git checkout main` | `git switch main` |
  | 새 브랜치 만들고 전환 | `git checkout -b feat` | `git switch -c feat` |
  | 커밋 살펴보기(detached) | `git checkout HEAD~1` | `git switch --detach HEAD~1` |
  | 파일 변경 버리기 | `git checkout -- a.txt` | `git restore a.txt` |
- **직접 해 본 것**: `git switch -c demo-sw`와 `git checkout -b demo-co`는 모두 새 브랜치를 만들며 전환했다. `git checkout -- a`로 파일의 수정이 되돌려졌고, `git switch -c`처럼 값 없이 쓰면 "switch `c' requires a value" 오류가 났다. `git checkout HEAD~1`은 "detached HEAD" 안내를 보였다.
- **무엇을 쓸까(이 지도의 제안)**: 새로 배운다면 `switch`/`restore`가 의도가 분명하다. 다만 오래된 문서·스크립트·AI가 쓴 명령에는 `checkout`이 많으니 둘 다 읽을 줄 알아야 한다. 에이전트용 [브랜치 작업](#branch-per-agent-task)에는 `git switch -c ai/<작업>`이 안전하다.

## 그림으로 보기
```mermaid
flowchart TD
  C["git checkout: 올인원"] --> S["git switch: 브랜치 전환·생성"]
  C --> R["git restore: 파일 복원"]
```
```mermaid
flowchart LR
  A["git checkout -b feat"] -->|"같은 의미"| B["git switch -c feat"]
  C["git checkout -- a.txt"] -->|"같은 의미"| D["git restore a.txt"]
```

## 예시
AI가 설명서에서 `git checkout -b fix-typo`를 알려 주었다. 최신 Git에서는 `git switch -c fix-typo`로 같은 일을 할 수 있고, 파일만 되돌리려면 `git restore README.md`를 쓴다(직접 실행해 확인한 대응).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `git switch` | 브랜치 전환·생성 전용 |
| `git checkout` | 브랜치·파일·커밋 모두 처리하는 옛 올인원 |
| `git restore` | 파일 상태 복원 전용 |
| [fast-forward 병합](#fast-forward-merge) | 브랜치를 합치는 일, 전환과 별개 |

## 더 읽을거리
- [git-switch 문서](https://git-scm.com/docs/git-switch) — 옵션·`-c`/`--detach`/`-`(직접 확인, 1차 출처).
