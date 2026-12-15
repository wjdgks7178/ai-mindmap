# gitignore로 비밀 제외

> `.gitignore`는 Git이 **추적·커밋하지 않을 파일 목록**을 적는 파일이다. API 키가 든 `.env` 같은 파일을 여기에 넣어 실수로 커밋·푸시하는 것을 막는다. 단, **이미 커밋된 비밀은 `.gitignore`로 해결되지 않고 즉시 폐기(재발급)해야 한다.**

## 쉽게 말하면
이삿짐 목록에서 "금고(비밀 키)는 트럭에 싣지 않는다"고 적어 두는 것과 같다. 이미 트럭에 실려 떠난 뒤에 목록을 고쳐도 소용없으니 금고 열쇠를 바꿔야 한다.

## 자세히
GitHub 문서(Ignoring files, About secret scanning)를 직접 열어 확인했다.
- **기본 사용**: 저장소 루트에 `.gitignore`를 만들고 **커밋**해서 복제하는 다른 사람도 같은 규칙을 갖게 한다. 패턴 문법은 이 GitHub 문서에서 다루지 않고 Git 문서와 `github/gitignore` 템플릿 저장소, gitignore.io를 안내한다.
- **이미 추적 중인 파일**: 규칙은 이미 저장소에 있는 파일에는 적용되지 않는다. 문서 표현으로 "무시 규칙을 추가하기 전에 파일을 **추적 해제**해야" 하며 `git rm --cached 파일명`을 쓴다. 이 명령은 **추적만 멈출 뿐 과거 커밋에서는 지우지 못한다.**
- **전역 무시**: `~/.config/git/ignore`는 컴퓨터의 모든 저장소에 적용된다. 로컬 전용 제외는 `.git/info/exclude`(커밋되지 않음).
- **비밀이 이미 커밋·푸시됐다면**: GitHub의 시크릿 스캐닝은 **모든 브랜치의 Git 이력**에서 하드코딩된 키·비밀번호·토큰을 찾아 알림을 만든다(이슈·PR·위키 등도 검사). 노출됐다면 **즉시 비밀을 폐기·재발급**하라고 문서는 말한다. 이력에서 지우는 작업은 시간이 많이 들고 폐기 후에는 대개 불필요하다고 덧붙인다. (푸시 보호 기능은 이 페이지에서 확인하지 못했다.)
- **실천 규칙**(이 지도의 정리):
  1. 프로젝트를 시작하자마자 `.gitignore`에 `.env`, `*.pem`, `secrets/`를 넣는다.
  2. 키는 환경변수·비밀 관리 도구로 읽고, 저장소에는 `.env.example`(값 없는 견본)만 올린다.
  3. AI 코딩 도구가 만든 코드에서 키가 하드코딩되지 않았는지 커밋 전에 검색한다.
  4. 실수로 푸시했다면 먼저 **키를 폐기**하고 새 키를 발급한다.
- 한계: `.gitignore`는 실수 방지 장치일 뿐 보안 통제가 아니다. 이미 외부에 노출된 키는 되돌릴 수 없다.

## 그림으로 보기
```mermaid
flowchart LR
  E[".env (키)"] --> G{".gitignore에 있음?"}
  G -->|"예"| S["커밋되지 않음"]
  G -->|"아니오"| C["커밋·푸시 위험"]
  C --> X["폐기·재발급이 우선"]
```
```mermaid
flowchart TD
  T["이미 추적 중인 파일"] --> RM["git rm --cached"]
  RM --> IG["그다음 .gitignore에 추가"]
  RM -.->|"과거 커밋은 남음"| H["이력의 비밀은 폐기로 해결"]
```

## 예시
```gitignore
# .gitignore
.env
*.pem
secrets/
```
```sh
git rm --cached .env      # 이미 추적 중이면 추적 해제
echo ".env" >> .gitignore
```
- AI에게 "OpenAI 키를 코드에 넣어 줘"라고 시키지 말고 `process.env.API_KEY`처럼 환경변수에서 읽도록 지시한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `.gitignore` | 앞으로 추적하지 않을 파일 목록 |
| `git rm --cached` | 이미 추적 중인 파일의 추적 해제 |
| 시크릿 스캐닝 | 이력에서 노출된 비밀을 탐지·알림 |
| 키 폐기 | 노출된 비밀을 무효화하는 근본 조치 |

## 더 읽을거리
- [Ignoring files (GitHub Docs)](https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files) — 사용법과 추적 해제.
- [About secret scanning (GitHub Docs)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) — 이력 검사와 폐기 권고.
