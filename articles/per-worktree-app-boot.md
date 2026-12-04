# worktree별 앱 부팅

> 에이전트가 작업하는 **git worktree(브랜치별 작업 폴더)마다 앱을 따로 띄울 수 있게** 만들어, 변경마다 격리된 인스턴스에서 버그를 재현하고 수정을 직접 검증하게 하는 설정이다.

## 쉽게 말하면
요리사마다 자기 조리대와 가스레인지가 있으면 서로의 음식을 건드리지 않고 간을 볼 수 있다. 공용 주방 하나를 같이 쓰면 누가 뭘 망쳤는지 모른다.

## 자세히
(출처: OpenAI "Harness engineering" 원문(사용자 지식 기반 raw 사본)을 열어 확인, 2026-12-04. 수치와 효과는 OpenAI 팀 자체 보고.)
- **문제(원문)**: 코드 처리량이 늘자 병목이 **사람의 QA 용량**이 됐다. 고정 제약이 사람의 시간과 주의이므로, 앱 UI·로그·메트릭을 **에이전트가 직접 볼 수 있게(legible)** 만드는 쪽으로 투자했다.
- **방법(원문)**: "앱을 **git worktree마다 부팅 가능**하게 만들어 Codex가 변경마다 인스턴스 하나를 띄우고 조작하게" 했다. 또 **Chrome DevTools Protocol**을 에이전트 런타임에 연결하고 DOM 스냅샷·스크린샷·내비게이션용 스킬을 만들어, 에이전트가 버그를 재현하고 수정을 검증하고 UI 동작을 직접 추론했다.
- **관측성 연결**: 로그·메트릭·트레이스를 worktree별로 임시로 띄운 로컬 스택에 두었다([에이전트용 관측성 스택](#agent-observability-stack)).
- **성과(원문)**: 단일 Codex 실행이 한 작업에 **6시간 이상** 매달리는 일도 흔하다고 한다.
- **실무 적용(해석)**: `git worktree add ../feat-x feat-x` 후 포트 충돌을 피하려 worktree별로 포트·DB 이름을 다르게 주고, 부팅 스크립트를 한 줄(`make dev-up`)로 만들어 AGENTS.md에 적는다.
- **주의(해석)**: 데이터베이스·외부 서비스 공유 시 충돌, 종료 때 정리(남는 프로세스·컨테이너).

## 그림으로 보기
```mermaid
flowchart TD
  M["main 저장소"] --> W1["worktree A: feat-a"]
  M --> W2["worktree B: feat-b"]
  W1 --> A1["앱 인스턴스 A 포트 3001"]
  W2 --> A2["앱 인스턴스 B 포트 3002"]
  A1 --> V1["에이전트가 재현·검증"]
```
```mermaid
sequenceDiagram
  participant AG as 에이전트
  participant W as worktree
  participant APP as 앱
  AG->>W: 변경
  AG->>APP: 부팅·UI 조작(DevTools)
  APP-->>AG: 스크린샷·로그
  AG->>W: 수정 후 다시 검증
```

## 예시
```bash
git worktree add ../feat-login feat-login
cd ../feat-login && PORT=3101 DB_NAME=app_feat_login make dev-up
```
- 사람 리뷰 전에 에이전트가 스크린샷과 로그를 첨부해 "이 변경이 동작함"을 보고.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| worktree별 부팅 | 변경마다 격리된 앱 인스턴스 |
| 하나의 개발 서버 | 여러 변경이 섞임 |
| [에이전트용 관측성 스택](#agent-observability-stack) | 그 인스턴스의 로그·메트릭을 질의 |
| CI | 푸시 이후 자동 검증 |

## 더 읽을거리
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — worktree별 부팅과 DevTools(원문 확인).
- [git worktree 문서](https://git-scm.com/docs/git-worktree) — 명령 자체(이 노드에서 열어 확인하지 않음, 참고용).
