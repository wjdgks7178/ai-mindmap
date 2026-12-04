# 포크 PR과 시크릿

> 외부 기여자의 포크에서 온 PR의 코드는 신뢰할 수 없으므로, GitHub Actions는 기본적으로 포크 PR 워크플로에 시크릿을 넘기지 않는다. `pull_request_target` 등으로 이 보호를 우회해 외부 코드를 실행하면 "pwn request" 취약점이 된다.

## 쉽게 말하면
모르는 사람이 가져온 택배(PR 코드)를 금고방(시크릿이 있는 환경)에서 뜯어 보면 안 된다. 택배는 검사실(권한 없는 환경)에서 열고, 결과 보고서만 금고방으로 가져와야 한다. 검사실에서 열면 폭탄이어도 피해가 작다.

## 자세히
(출처: GitHub Docs "Using secrets in GitHub Actions", GitHub Security Lab "Preventing pwn requests"를 열어 확인, 2026-12-04.)
- **기본 보호(문서)**: `GITHUB_TOKEN`을 제외하고 시크릿은 **포크에서 트리거된 워크플로에 전달되지 않는다**. 재사용 워크플로에도 자동 전달되지 않고, Dependabot 트리거 워크플로도 시크릿에 접근할 수 없다.
- **pwn request(Security Lab)**: `pull_request_target`로 트리거된 워크플로가 포크 PR의 코드를 **체크아웃해 실행**하면, 이 트리거는 대상 저장소 맥락(읽기·쓰기 토큰과 시크릿)에서 돌기 때문에 공격자의 빌드 스크립트·패키지 설치 훅·테스트가 쓰기 권한을 얻거나 시크릿을 훔칠 수 있다. 시크릿이 없어도 저장소 토큰이 메모리에 있고 `actions/checkout`은 기본적으로 자격 증명을 유지하므로 실행 중인 코드가 읽을 수 있다.
- **원칙**: PR 내용은 신뢰할 수 없는 입력이다. 빌드 파일·패키지 스크립트·테스트 모두 공격자 코드를 실행할 수 있다. 차이(diff)나 grep처럼 데이터로 다루는 것이 실행보다 안전하다.
- **완화(Security Lab)**: ① 쓰기·시크릿이 필요 없으면 평범한 `pull_request` 트리거(포크 PR은 읽기 전용 토큰·시크릿 없음) ② **두 워크플로 분리** — 권한 없는 `pull_request` 워크플로가 빌드해 결과를 아티팩트로 저장하고, 권한 있는 `workflow_run` 워크플로가 이를 내려받아 PR에 댓글·갱신. 권한 맥락에서 아티팩트를 실행하지 않는다 ③ "safe to test" 라벨 승인은 임시방편(승인 후 실행 전에 공격자가 새 커밋을 푸시할 수 있음) ④ 수정은 이미 열린 PR에는 적용되지 않으니(옛 워크플로 사용) 닫거나 리베이스.
- **AI 에이전트와의 연결(제안)**: 에이전트가 외부 PR·이슈 내용을 읽고 CI·도구를 돌리는 구조도 같은 위협 모델이다. 외부 텍스트는 신뢰 못 할 입력이라 [프롬프트 인젝션](#prompt-injection)·[데이터 유출](#data-exfiltration)의 입구가 된다.

## 그림으로 보기
```mermaid
flowchart TD
  F["포크 PR"] --> T{"트리거"}
  T -->|"pull_request"| S["읽기 토큰 · 시크릿 없음 · 안전"]
  T -->|"pull_request_target + PR 코드 실행"| X["쓰기 토큰·시크릿 노출: pwn request"]
```
```mermaid
sequenceDiagram
  participant P as pull_request (권한 없음)
  participant A as 아티팩트
  participant W as workflow_run (권한 있음)
  P->>A: 빌드·테스트 결과 저장
  W->>A: 내려받아 데이터로만 사용
  W->>W: PR 댓글·라벨 (아티팩트 실행 금지)
```

## 예시
오픈소스 저장소: 외부 PR 테스트는 `pull_request`로 시크릿 없이 실행하고, 커버리지 요약 댓글은 `workflow_run` 워크플로가 결과 JSON을 읽어 단다. `pull_request_target`에서 `actions/checkout` 후 `npm install`을 하지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pull_request(포크) | 읽기 토큰·시크릿 없음 |
| pull_request_target | 대상 저장소 맥락, 위험한 사용 시 취약 |
| [환경 시크릿](#environment-secrets) | 시크릿 범위 설계 |
| [OIDC 클라우드 인증](#oidc-cloud-auth) | 저장 키 없는 인증 |

## 더 읽을거리
- [Preventing pwn requests (GitHub Security Lab)](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/) — pull_request_target 위험, 두 워크플로 패턴(열어서 확인).
- [Using secrets in GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions) — 포크·Dependabot 제한(열어서 확인).
