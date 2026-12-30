# 셸 시작 파일 위험

> `.bashrc`, `.zshrc`, `.profile`, `.envrc` 같은 **셸 시작 파일**은 새 터미널을 열 때마다 자동으로 실행된다. AI 에이전트가 이 파일에 한 줄을 추가하면 이후 **사용자가 터미널을 열 때마다** 그 코드가 실행되므로 Claude Code는 이 파일들을 보호 파일로 취급한다.

## 쉽게 말하면
집 열쇠 꾸러미에 몰래 달아 둔 작은 마이크는 열쇠를 쓸 때마다 작동한다. 시작 파일에 심은 명령은 터미널을 열 때마다 조용히 같이 실행되는 마이크 같은 것이다.

## 자세히
(Claude Code 공식 문서 "Permission modes"의 보호 경로 절을 직접 읽었다. 발췌는 파일 목록 중간에서 끊겼다. 위험 설명은 일반 지식에 근거한 해석이다.)
- **보호 파일 중 셸 관련(문서)**: `.bashrc`, `.bash_profile`, `.bash_login`, `.bash_aliases`, `.bash_logout`, `.zshrc`, `.zprofile`, `.zshenv`, `.zlogin`, `.zlogout`, `.profile`, `.envrc`.
- **같은 부류로 보호되는 파일(문서)**: 패키지·도구 설정 `.npmrc`, `.yarnrc`, `bunfig.toml`, `.bazelrc`, 사전 커밋 도구 설정, `.devcontainer.json`, `.ripgreprc`, `pyrightconfig.json`, `.mcp.json`, `.claude.json`.
- **쓰기 처리(문서)**: `default`·`acceptEdits`는 확인, `auto`는 분류기 판단, `dontAsk`는 거부, `bypassPermissions`는 허용. **`permissions.allow` 규칙은 보호 경로 쓰기를 미리 승인하지 못한다**(안전 검사가 allow 규칙보다 먼저 실행).
- **위험 구조(해석)**: 시작 파일의 명령은 사용자의 모든 터미널 세션에서 사용자 권한으로 실행된다. 환경 변수(예: `PATH` 앞에 가짜 `git` 경로 추가), 별칭(`alias sudo=...`), 외부 서버 호출 같은 변경이 눈에 안 띄게 지속된다. `.envrc`는 direnv 같은 도구가 폴더 진입 시 자동 로드한다는 점에서 같은 성격이다(도구 동작은 이 글에서 직접 확인하지 않음).
- **대응(제안)**: 시작 파일은 에이전트 작업 영역 밖에 두고, 변경 승인 시 diff를 읽는다. 작업 후 `diff ~/.bashrc 백업`으로 확인한다. 홈 디렉터리를 마운트하지 않는 격리 환경에서 실행한다([에이전트 격리 환경](#isolated-agent-environment)).

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트가 .zshrc에 한 줄 추가"] --> T["사용자가 새 터미널 열기"]
  T --> R["시작 파일 자동 실행"]
  R --> X["심어 둔 명령이 사용자 권한으로 실행"]
```
```mermaid
flowchart TD
  F["셸 시작 파일 쓰기 시도"] --> S{"모드"}
  S -- default --> Q["확인"]
  S -- auto --> C["분류기"]
  S -- dontAsk --> D["거부"]
  S -- bypass --> A["허용"]
```

## 예시
- 에이전트가 "alias 편의를 위해 `.zshrc`를 고치겠다"고 하면 어떤 줄이 추가되는지 diff로 보고 `curl`·`eval`이 있는지 확인한다.
- 교육 활용: 시작 파일 diff 3개를 보고 이상한 것을 고르는 안전 점검 퀴즈.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 셸 시작 파일 | 터미널을 열 때 자동 실행 |
| git 훅 | git 이벤트 때 자동 실행 |
| 환경 변수 파일(.env) | 앱이 읽는 설정. 셸이 자동 실행하지 않는 경우가 많음 |
| [보호 경로](#protected-paths) | 둘 다 포함되는 보호 대상 |

## 더 읽을거리
- [Claude Code — Permission modes (Protected paths)](https://code.claude.com/docs/en/permission-modes) — 보호 파일 목록과 모드별 처리(직접 읽음).
