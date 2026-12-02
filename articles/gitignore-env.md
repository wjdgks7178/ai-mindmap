# gitignore에 .env 넣기

> API 키 같은 비밀이 든 `.env` 파일을 `.gitignore`에 적어 Git이 추적·커밋하지 않게 하는 첫 방어선. 단, 이미 커밋된 파일과 이력에 남은 비밀은 이것만으로 해결되지 않는다.

## 쉽게 말하면
편지 봉투에 "공개 게시판에 붙이지 말 것" 목록을 적어 두는 것과 같다. 앞으로 붙일 때는 걸러 주지만, 이미 게시판에 붙은 편지를 떼어 주거나 누가 본 내용을 지워 주지는 않는다.

## 자세히
(GitHub Docs "Ignoring files"와 "About secret scanning" 직접 확인 2026-12, 임시 저장소에서 아래 상황을 직접 실행해 확인.)
- **설정**: 저장소 루트 `.gitignore`에 `.env` 한 줄을 적고 커밋해 팀과 공유한다. 템플릿은 `github/gitignore` 저장소나 gitignore.io에 있다. 개인 전역 규칙은 `~/.config/git/ignore`, 저장소 로컬 전용(커밋 안 됨)은 `.git/info/exclude`.
- **함정 1: 이미 추적 중이면 효과 없음**. 문서: 이미 커밋된 파일은 규칙을 추가해도 계속 추적된다. 먼저 `git rm --cached .env`로 추적을 끊어야 한다. 직접 실험에서 `.env`를 먼저 커밋한 뒤 `.gitignore`에 적었더니 `git status`가 `.env`를 계속 수정 파일(M)로 보였고, `git rm --cached .env` 후에야 무시되었다(`git check-ignore -v .env`로 규칙 확인).
- **함정 2: 이력에는 남는다**. 추적을 끊어도 과거 커밋에는 값이 남는다. 실험에서 `git show HEAD~1:.env`가 이전 비밀 값을 그대로 보여 주었다. GitHub 문서는 ignore 규칙이 이미 이력에 있는 비밀에 영향을 주는지 밝히지 않으므로 그렇게 가정하면 안 된다.
- **이미 올렸다면**: GitHub 문서의 권고는 **즉시 해당 자격 증명을 폐기·교체(rotate)**하는 것이다. 이력에서 지우는 일은 시간이 많이 들고 자격 증명을 폐기한 뒤에는 대개 불필요하다는 설명이다. 유효성 검사로 아직 살아 있는 비밀인지 확인해 우선순위를 정할 수도 있다.
- **시크릿 스캐닝**: 모든 브랜치의 전체 이력과 이슈·PR·위키 텍스트에서 하드코딩된 자격 증명을 찾아 알림을 만든다. 공개 저장소는 무료이고 비공개 조직 저장소는 GitHub Secret Protection 등 조건이 필요하다(문서 기준). 탐지율·누락은 문서에 없다. 푸시 보호는 이번에 확인한 페이지에 없다.
- **함께 하는 습관(이 지도의 제안)**: `.env.example`(빈 값 샘플)만 커밋, 비밀은 비밀 관리 도구에, 커밋 전 `git status`/`git diff --staged` 확인, 에이전트에게 `.env` 읽기·쓰기 금지 규칙([파괴적 명령 차단](#destructive-command-guard)).

## 그림으로 보기
```mermaid
flowchart LR
  A[".env 작성"] --> B[".gitignore에 .env 추가"]
  B --> C["git add . 해도 제외"]
  C --> D["저장소에 비밀 안 올라감"]
```
```mermaid
flowchart TD
  X[".env를 이미 커밋"] --> Y["gitignore만 추가: 계속 추적됨"]
  Y --> Z["git rm --cached .env"]
  Z --> W["추적 해제, 단 과거 이력엔 남음"]
  W --> V["키 폐기·교체가 우선"]
```

## 예시
신입이 `.env`를 커밋한 채 PR을 올렸다. `.gitignore`만 추가하는 대신 먼저 API 키를 폐기해 새 키를 발급하고, `git rm --cached .env`로 추적을 끊은 뒤 `.env.example`을 만들었다. 새 키는 로컬 `.env`에만 둔다(가상 사례, 명령은 직접 실행해 확인).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `.gitignore` | 앞으로 추적하지 않을 파일 목록 |
| `git rm --cached` | 이미 추적 중인 파일의 추적 해제 |
| 키 폐기(rotate) | 노출된 비밀을 무효화 |
| 시크릿 스캐닝 | 저장소에서 노출된 비밀을 찾아 알림 |

## 더 읽을거리
- [Ignoring files (GitHub Docs)](https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files) — 위치·범위·이미 추적된 파일(직접 확인).
- [About secret scanning (GitHub Docs)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) — 노출 시 폐기 권고(직접 확인).
