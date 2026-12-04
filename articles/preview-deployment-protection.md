# 프리뷰 접근 보호

> Vercel 프리뷰 배포를 아무나 보지 못하게 로그인·링크·우회 토큰으로 접근을 제한하는 기능(Deployment Protection). 새 프로젝트는 기본적으로 Vercel 계정 로그인이 필요하고, 자동화·AI 에이전트는 별도 우회 수단이 필요하다.

## 쉽게 말하면
공사 중인 매장 앞에 "관계자 외 출입 금지" 가림막을 치는 것이다. 팀원은 사원증(Vercel 로그인)으로 들어가고, 외부 손님에게는 일회용 출입증(공유 링크)을 준다. 순찰 로봇(자동 테스트·에이전트)에게는 전용 출입 토큰을 준다.

## 자세히
(출처: Vercel 공식 문서 "Environments"의 FAQ를 열어 확인, 2026-12-04. 보호 방식 세부 문서는 열지 못했다.)
- **기본값**: 새 프로젝트는 **Standard Protection**과 **Vercel Authentication**으로 시작한다(팀이 다른 기본값을 정하지 않았다면). 프리뷰 방문자는 프로젝트에 접근 권한이 있는 Vercel 계정으로 로그인해야 하고, **프로덕션 도메인은 공개**로 유지된다.
- **외부 공유**: 접근 요청을 승인하거나 **Shareable Link**를 보낸다. 보호 방식과 범위는 프로젝트의 Deployment Protection 설정에서 바꾼다.
- **검색 색인**: 프리뷰 배포에는 `X-Robots-Tag: noindex` 헤더가 기본으로 붙는다(고유 배포 URL로 연 프로덕션 배포에도). 그러나 **브랜치에 연결한 사용자 도메인**(예: `staging.example.com`)에는 붙지 않아 검색엔진이 색인할 수 있으니 보호하거나 직접 헤더를 추가한다. 확인은 `curl -I`로 `x-robots-tag: noindex`를 본다.
- **AI 에이전트가 테스트하려면**: HTTP 요청만 보내는 에이전트는 로그인 화면을 통과할 수 없다. 문서가 안내하는 방법: ① Vercel MCP — `web_fetch_vercel_url`(접근 가능한 보호된 배포를 가져옴), `get_access_to_vercel_url`(브라우저 도구가 열 임시 Shareable Link 생성) ② `vercel curl`(전체 프리뷰 URL을 주면 CLI가 보호 우회 토큰을 붙임) ③ **Protection Bypass for Automation** — 우회 비밀값을 에이전트·CI에 저장하고 `x-vercel-protection-bypass` 헤더로 보냄. 브라우저를 직접 조작하는 에이전트는 별도 안내가 있다.
- **보안 주의(제안)**: 우회 비밀값은 [범위 제한 자격 증명](#scoped-credentials)처럼 취급 — 에이전트 환경에만 두고 로그·프롬프트에 노출하지 않는다([데이터 유출](#data-exfiltration)).

## 그림으로 보기
```mermaid
flowchart TD
  V["방문자 → 프리뷰 URL"] --> P{"Deployment Protection"}
  P -->|"Vercel 로그인·권한 있음"| OK["열람"]
  P -->|"Shareable Link"| OK
  P -->|"x-vercel-protection-bypass 헤더"| OK
  P -->|"없음"| X["로그인 요구·차단"]
```
```mermaid
flowchart LR
  AG["AI 에이전트 테스트"] --> M1["Vercel MCP web_fetch_vercel_url"]
  AG --> M2["vercel curl"]
  AG --> M3["Bypass for Automation 헤더"]
```

## 예시
CI에서 Playwright로 프리뷰를 점검: 우회 비밀값을 CI 비밀 저장소에 두고 요청 헤더 `x-vercel-protection-bypass: <값>`을 붙인다. 외부 고객에게 시안을 보여 줄 때는 Shareable Link를 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프리뷰 접근 보호 | 프리뷰를 보는 사람 제한 |
| noindex 헤더 | 검색 색인 방지(접근 차단 아님) |
| [프리뷰 환경 변수](#preview-env-variables) | 프리뷰가 쓰는 설정 값 |
| [커스텀 스테이징 환경](#custom-staging-environment) | 브랜치 도메인 색인 주의 |

## 더 읽을거리
- [Environments (Vercel Docs)](https://vercel.com/docs/deployments/environments) — FAQ: 누가 프리뷰를 볼 수 있나, 에이전트 테스트(열어서 확인).
