# git 훅을 통한 지속적 침투

> git 훅(`.git/hooks/`의 스크립트)은 커밋·체크아웃·푸시 같은 **git 이벤트가 일어날 때마다 자동 실행**되는 프로그램이다. AI 에이전트가 한 번 쓴 훅 파일이 이후에도 계속 실행되므로 `.git`을 **보호 경로**로 두고 쓰기 전에 확인한다.

## 쉽게 말하면
집 현관문에 "문이 열릴 때마다 이 스피커를 켜라"는 장치를 한번 몰래 달아 두면, 나중에 직접 오지 않아도 문이 열릴 때마다 작동한다. 훅은 git 저장소에 달 수 있는 그런 자동 장치다.

## 자세히
(git 공식 문서 githooks와 Claude Code 공식 문서 "Permission modes"의 보호 경로 절을 직접 읽었다. "지속적 침투" 위험 해석은 이 문서의 해석이며 Claude Code 문서는 보호 이유를 발췌에서 명시하지 않았다.)
- **훅이란(git 문서)**: 기본 위치는 `$GIT_DIR/hooks/`(보통 `.git/hooks/`)이며 `core.hooksPath` 설정으로 바꿀 수 있다. 실행 권한이 있는 파일만 동작한다. 각 훅은 특정 이벤트에 git이 실행하는 프로그램이다.
- **자동 실행 이벤트 예(git 문서)**: `pre-commit`(커밋 전, 비정상 종료 시 커밋 중단, `--no-verify`로 우회 가능), `post-checkout`(체크아웃·스위치·클론 후), `post-merge`(병합·`git pull` 후), `pre-push`(푸시 전, 비정상 종료 시 중단).
- **전파 범위**: `.git/hooks`는 추적되는 작업 트리가 아니라 보통 클론으로 전달되지 않는다(일반 git 지식, 문서에서 직접 확인하지 않음). 팀은 훅을 추적 폴더에 두고 `core.hooksPath`로 지정하기도 한다.
- **위험(해석)**: 에이전트가 `.git/hooks/`에 스크립트를 쓰거나 `core.hooksPath` 설정(`.git/config`, `.gitconfig`)을 바꾸면, 이후 사용자의 평범한 `git commit`·`git pull`마다 그 코드가 **사용자 권한으로** 실행될 수 있다. 에이전트 세션이 끝난 뒤에도 남는다.
- **Claude Code의 보호(문서)**: 보호 디렉터리에 `.git`, `.config/git`, `.husky`가, 보호 파일에 `.gitconfig`, `.gitmodules`, `.pre-commit-config.yaml`, `lefthook` 설정이 있다. 기본·acceptEdits 모드는 확인을 요구하고 auto 모드는 분류기가 판단하며 dontAsk는 거부, bypass는 허용한다. `permissions.allow`로 미리 승인할 수 없다(안전 검사가 allow 규칙보다 먼저 실행).
- **점검 습관(제안)**: 에이전트 작업 후 `git config --get core.hooksPath`와 `.git/hooks/`에 낯선 실행 파일이 없는지 본다.

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트가 훅 파일 작성"] --> H[".git/hooks/pre-commit"]
  H --> E["이후 git commit 때마다 실행"]
  E --> U["사용자 권한으로 코드 실행"]
```
```mermaid
flowchart TD
  W["쓰기 시도: .git, .husky, .gitconfig"] --> M{"모드"}
  M -- default·acceptEdits --> P["확인"]
  M -- auto --> C["분류기 판단"]
  M -- dontAsk --> D["거부"]
  M -- bypass --> A2["허용"]
```

## 예시
- 코딩 에이전트가 "커밋 전에 검사하게 해 줄게"라며 `.git/hooks/pre-commit`을 만들려 하면 승인 요청이 뜬다. 내용을 읽고 의도한 검사인지 확인한다.
- 교육 활용: 훅 스크립트 3개(정상 린트, 이상한 네트워크 호출, 환경 변수 전송)를 읽고 위험한 것을 찾는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| git 훅 | git 이벤트에 자동 실행되는 로컬 스크립트 |
| CI 워크플로 | 서버에서 실행되고 저장소에 파일로 공유됨 |
| Claude Code 훅 | 에이전트 도구 호출에 붙는 별개의 훅 |
| [보호 경로](#protected-paths) | 훅 파일이 있는 `.git` 등 보호 대상 |

## 더 읽을거리
- [githooks — git 공식 문서](https://git-scm.com/docs/githooks) — 훅 위치, 이벤트, 실행(직접 읽음).
- [Claude Code — Permission modes (Protected paths)](https://code.claude.com/docs/en/permission-modes) — 보호 디렉터리·파일 목록(직접 읽음, 마지막 약 3.1만 자 제외).
