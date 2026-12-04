# 커스텀 스테이징 환경

> Vercel의 Pro·Enterprise 플랜에서 `staging`·`QA`처럼 이름을 붙여 만드는 별도 환경. 브랜치 추적, 고정 도메인, 전용 환경 변수를 갖고 프로덕션 직전의 장기 시험장 역할을 한다.

## 쉽게 말하면
식당 오픈 전 리허설을 하는 "리허설 홀"이다. 손님용 홀(프로덕션)과 같은 구조지만 간판·결제기·재료 창고가 따로라서 실수해도 손님에게 영향이 없다.

## 자세히
(출처: Vercel 공식 문서 "Environments"(최종 갱신 표기 2026-09-17)를 열어 확인, 2026-12-04. 가격·한도는 바뀔 수 있다.)
- **기본 환경 3가지**: Local, Preview, Production. 커스텀 환경은 **Pro·Enterprise**에서 만들 수 있고 각 환경은 고유한 환경 변수(DB 연결 정보·API 키)를 가진다. 팀 소유자와 프로젝트 관리자가 만들고 수정한다.
- **만드는 법(대시보드)**: 프로젝트 Environments 설정 → Create Environment → 이름(예: `staging`) + 선택 사항: **Branch Tracking**(일치하는 브랜치에 푸시하면 자동 배포), **Attach a Domain**(고정 URL), **Import variables**(다른 환경 변수로 씨앗을 채움).
- **스테이징 워크플로 3가지(문서 표)**
  1. 커스텀 스테이징 환경 — 브랜치 추적·도메인·변수가 있는 이름 있는 환경, Pro·Enterprise
  2. 프리뷰 브랜치 — 상시 `staging` 브랜치 + 도메인 + 브랜치별 변수, 모든 플랜(Hobby 포함)
  3. 스테이징된 프로덕션 배포 — 프로덕션 설정으로 빌드를 검증한 뒤 프로덕션 도메인에 할당
- **CLI**: `vercel deploy --environment=staging`, `vercel pull --environment=staging`, `vercel env add MY_KEY --environment staging`.
- **가격·한도(문서)**: 프로젝트당 포함 수 Pro 1개·Enterprise 12개, 5개 묶음당 월 $50 추가, 최대 Pro 16개·Enterprise 22개.
- **함정**: 커스텀 환경에서 `VERCEL_ENV`는 `preview`로 나오므로 구분하려면 `VERCEL_TARGET_ENV`를 읽는다([프리뷰 환경 변수](#preview-env-variables)). 변수를 다른 환경에서 임포트했다면 스테이징용 서비스 값인지 검토. 브랜치에 연결한 도메인(예: `staging.example.com`)은 `noindex` 헤더가 자동으로 붙지 않아 검색엔진에 색인될 수 있다.
- **프리뷰 보호**: 새 프로젝트의 프리뷰는 기본적으로 Vercel 로그인을 요구한다. AI 에이전트가 테스트하려면 Vercel MCP나 우회 토큰 등을 쓴다(문서 FAQ).

## 그림으로 보기
```mermaid
flowchart LR
  L["Local"] --> PV["Preview (PR·브랜치)"]
  PV --> ST["Custom: staging (브랜치 추적·도메인·전용 변수)"]
  ST --> PR["Production"]
```
```mermaid
flowchart TD
  P["push to staging 브랜치"] --> BT{"Branch Tracking 일치"}
  BT --> D["staging 환경에 배포"]
  D --> U["staging.example.com 이 최신 배포를 가리킴"]
```

## 예시
```bash
vercel deploy --environment=staging
vercel env add STRIPE_KEY --environment staging
```
`staging.example.com`에서 결제 테스트 키로 점검한 뒤 `main`에 병합해 프로덕션에 반영한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 커스텀 스테이징 환경 | 이름 있는 장기 환경, 유료 플랜 |
| [프리뷰 환경 변수](#preview-env-variables) | 모든 비프로덕션 배포의 공통 변수 |
| 프리뷰 브랜치 스테이징 | 무료 플랜에서도 쓰는 대안 |
| [배포 승격(promote)](#promote-deployment) | 검증된 빌드를 프로덕션에 올림 |

## 더 읽을거리
- [Environments (Vercel Docs)](https://vercel.com/docs/deployments/environments) — 커스텀 환경, 스테이징 워크플로, 가격·한도(열어서 확인).
