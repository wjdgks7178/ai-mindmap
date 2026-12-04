# OIDC 클라우드 인증

> GitHub Actions 같은 CI가 클라우드에 접속할 때 장기 키를 시크릿으로 저장하는 대신, 작업(job)마다 발급되는 신원 토큰(OIDC)을 클라우드에 제시하고 짧게 사는 접근 토큰을 받는 방식.

## 쉽게 말하면
출입증을 직원에게 영구 발급하는 대신, 오늘 근무 확인서(신원 토큰)를 보여 주면 경비실이 "오늘 하루 유효한 임시 출입증"을 내주는 것이다. 임시 출입증은 그날 일이 끝나면 저절로 무효가 된다. 분실해도 피해가 하루로 제한된다.

## 자세히
(출처: GitHub Docs "OpenID Connect" 개념 문서를 열어 확인, 2026-12-04. `id-token: write` 권한 설정은 이 페이지에 없어 확인하지 못했다.)
- **문제**: OIDC 없이는 클라우드 자격 증명을 만들어 GitHub 시크릿으로 복제해 저장해야 한다. 유출되면 오래 유효한 키가 노출된다.
- **OIDC 방식**: 클라우드 쪽에 신뢰 관계를 설정해 두므로 클라우드 자격 증명을 GitHub에 저장하지 않는다. 작업마다 GitHub의 OIDC 제공자가 JWT를 만들고, 워크플로 단계가 이를 요청해 클라우드에 제시하면 클라우드가 클레임을 검증한 뒤 **짧게 사는 접근 토큰**을 돌려준다.
- **토큰 클레임(문서 예시)**: `sub`(워크플로 맥락, 예: `repo:octo-org/octo-repo:environment:prod`), `repository`, `environment`(예: `prod`), `ref`(예: `refs/heads/main`).
- **클라우드 쪽 조건**: 클라우드 역할의 OIDC 신뢰 정의가 이 클레임에 조건을 걸고, 제공자는 토큰이 조건에 맞을 때만 접근을 준다. 예: "저장소 X의 `main` 브랜치, `prod` 환경에서만".
- **수명**: 클라우드 접근 토큰은 "단일 작업에만 유효"하고 이후 자동 만료. 문서 예시 OIDC 토큰은 발급 5분 뒤 만료.
- **효과**: 장기 키가 없으므로 [범위 제한 자격 증명](#scoped-credentials)과 같은 원리를 CI에 적용한 것이다. 조건을 좁게(특정 브랜치·환경) 써야 효과가 크다.
- **에이전트 시사점(제안)**: AI 에이전트가 배포에 쓰는 CI도 OIDC를 쓰고 `environment` 조건으로 프로덕션 접근을 승인 환경에만 연다([환경 시크릿](#environment-secrets)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant W as 워크플로 job
  participant G as GitHub OIDC 제공자
  participant C as 클라우드
  W->>G: JWT 요청
  G-->>W: JWT(sub·repository·environment·ref)
  W->>C: JWT 제시
  C->>C: 신뢰 조건 검증
  C-->>W: 단기 접근 토큰 (job 동안만)
```
```mermaid
flowchart LR
  L["장기 키를 시크릿에 저장"] --> R1["유출 시 장기 위험"]
  O["OIDC: 키 없음 + 단기 토큰"] --> R2["유출 피해 제한"]
```

## 예시
클라우드 역할 신뢰 조건: `repository == "octo-org/octo-repo"` 그리고 `environment == "prod"`. 이 조건에 맞는 워크플로만 배포 권한 토큰을 받는다. 다른 저장소·브랜치의 워크플로는 거부된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OIDC 인증 | 신원 토큰으로 단기 자격 증명 교환 |
| 저장된 시크릿 키 | 장기 키를 GitHub에 보관 |
| [환경 시크릿](#environment-secrets) | 특정 환경에만 열리는 저장 값 |
| [범위 제한 자격 증명](#scoped-credentials) | 같은 철학의 일반 개념 |

## 더 읽을거리
- [OpenID Connect (GitHub Docs)](https://docs.github.com/en/actions/concepts/security/openid-connect) — 개념, 클레임, 수명(열어서 확인).
