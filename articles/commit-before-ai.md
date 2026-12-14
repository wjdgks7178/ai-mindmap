# AI 작업 전 커밋 습관

> AI에게 코드를 크게 고치게 하기 **전에 항상 현재 상태를 커밋**(또는 브랜치)해 두는 습관. 망쳐도 한 줄로 돌아올 수 있다.

## 쉽게 말하면
수술 전에 상태를 기록해 두듯, 시작 지점을 저장해 두면 실패해도 안전하다. 저장하지 않은 작업은 AI가 덮어쓰면 복구할 방법이 없다.

## 자세히
Pro Git의 reset 설명을 근거로 한 실무 습관이다.
- 이유: `git reset --hard`는 **커밋하지 않은 작업을 되돌릴 수 없게** 덮어쓴다. 반면 커밋된 작업은 `reflog`로 되살릴 수 있다. AI 에이전트가 파일을 대량 수정하거나 명령을 실행할 때 미커밋 변경이 가장 위험하다.
- 습관 3단계(제안): ① 작업 전 `git status`로 깨끗한지 확인 ② `git add -A && git commit -m "before AI: <작업명>"` ③ 별도 브랜치(`git checkout -b ai-task`)에서 시킨다.
- 작업 후: `git diff`로 변경을 읽고, 마음에 안 들면 `git restore .`(미커밋 변경 폐기) 또는 `git reset --hard <커밋>`(주의). 공유한 뒤엔 [revert](#git-revert-vs-reset).
- 작은 단위로 자주 커밋하면 문제 구간을 좁히기 쉽다.
- 주의: `.env` 같은 비밀 파일은 커밋하지 않도록 `.gitignore`를 먼저 확인한다([환경 변수와 비밀값](#env-secrets)).

## 그림으로 보기
```mermaid
flowchart LR
  S["깨끗한 상태 확인"] --> C["커밋: before AI"]
  C --> B["AI 전용 브랜치"]
  B --> W["AI 작업"]
  W --> D{"결과 만족?"}
  D -->|"예"| M["diff 검토 후 병합"]
  D -->|"아니오"| R["브랜치 버리고 복귀"]
```
```mermaid
flowchart TD
  U["미커밋 작업"] -->|"AI가 덮어씀"| L["복구 불가"]
  K["커밋된 작업"] -->|"덮어써도"| RF["reflog로 복구 가능"]
```

## 예시
```bash
git status
git add -A && git commit -m "before AI: 로그인 폼 개선"
git checkout -b ai-login
# AI에게 작업 지시 → git diff 로 확인
```
- 바이브코딩 입문자에게 첫 번째로 가르칠 안전 습관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AI 작업 전 커밋 | 되돌릴 시작점 확보 |
| 백업(복사) | 파일 복사. git은 변경 이력 관리 |
| [revert vs reset](#git-revert-vs-reset) | 되돌리는 방법 |
| [브랜치](#git-branching) | 작업 격리 |

## 더 읽을거리
- [Reset Demystified (Pro Git)](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified) — --hard 위험과 reflog.
