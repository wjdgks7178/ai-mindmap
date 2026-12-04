# 프리뷰 환경 변수

> Vercel에서 프로덕션 브랜치가 아닌 브랜치의 배포(프리뷰 배포)에만 적용되는 환경 변수. 프리뷰가 프로덕션 데이터·비밀 키를 건드리지 않고 시험용 값(테스트 DB·샌드박스 결제 키)을 쓰게 만든다.

## 쉽게 말하면
연습용 교실과 실제 시험장은 열쇠가 달라야 한다. 프리뷰 환경 변수는 "연습용 교실 열쇠"를 따로 걸어 두는 것이다. 연습 중에 실수로 시험장 금고(실제 결제·실제 DB)를 열 일이 없다.

## 자세히
(출처: Vercel 공식 문서 "Environment variables"(최종 갱신 표기 2026-09-17)를 열어 확인, 2026-12-04. Vercel 기능은 자주 바뀌므로 대시보드·문서를 확인.)
- **환경 세 가지 + 커스텀**: Production, Preview, Development, 그리고 커스텀 환경. 변수마다 적용 환경을 하나 이상 고른다.
- **Preview**: 프로덕션 브랜치(보통 `main`)가 아닌 브랜치로 푸시하거나 `vercel`을 실행할 때 만들어지는 프리뷰 배포에 적용된다. 모든 비프로덕션 브랜치에 적용하거나 **특정 브랜치**를 골라 적용할 수 있다(Vercel CLI 22.0.0 이상).
- **브랜치별 덮어쓰기**: 브랜치 전용 변수는 같은 이름의 다른 프리뷰 변수를 덮어쓴다. 브랜치마다 전체를 복제하지 않고 바꿀 값만 추가하면 된다.
- **변경은 새 배포에만**: 환경 변수 변경은 이전 배포에 적용되지 않는다. 대시보드 변경이 효과가 없다면 재배포.
- **함정(문서의 문제 해결 표)**: 프리뷰가 잘못된 값을 읽으면 변수가 Preview로 범위 지정되지 않았거나, 커스텀 환경에서 `VERCEL_ENV`가 `preview`로 나오는 것을 코드가 분기에 쓴 경우다 → 커스텀 환경 이름은 `VERCEL_TARGET_ENV`로 구분. Next.js의 `NEXT_PUBLIC_` 변수는 빌드 때 클라이언트 번들에 인라인되므로 `process.env[name]` 같은 동적 조회는 인라인되지 않는다.
- **비밀 관리**: 변수는 Config(권한 있는 멤버가 읽을 수 있음)와 Secret(저장 후 쓰기 전용) 중 선택한다. 총 크기는 배포당 64KB, 엣지 런타임은 변수당 5KB 제한.
- **AI 에이전트 맥락(제안)**: AI가 만든 앱이 프리뷰로 배포될 때 실제 API 키 대신 시험용·사용량 제한 키를 쓰게 하면 시행착오 비용이 줄어든다([범위 제한 자격 증명](#scoped-credentials)).

## 그림으로 보기
```mermaid
flowchart TD
  B["git push"] --> Q{"브랜치"}
  Q -->|"main (프로덕션 브랜치)"| P["Production 환경 변수"]
  Q -->|"그 외"| R["Preview 환경 변수"]
  R --> O["브랜치 전용 변수가 같은 이름을 덮어씀"]
```
```mermaid
flowchart LR
  D["Development: vercel env pull → .env.local"] --- V["Preview: 시험용 값"] --- X["Production: 실제 값"]
```

## 예시
- Production: `DATABASE_URL`=실제 DB, `STRIPE_KEY`=실제 키
- Preview(모든 브랜치): `DATABASE_URL`=스테이징 DB, `STRIPE_KEY`=테스트 키
- Preview(브랜치 `feature/new-checkout`만): `STRIPE_KEY`=별도 테스트 키(덮어쓰기)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Preview 변수 | 비프로덕션 브랜치 배포에 적용 |
| Production 변수 | 프로덕션 브랜치·`vercel --prod`에 적용 |
| Development 변수 | 로컬 `vercel dev`·`.env.local`용 |
| [커스텀 스테이징 환경](#custom-staging-environment) | 이름 있는 별도 환경 |

## 더 읽을거리
- [Environment variables (Vercel Docs)](https://vercel.com/docs/environment-variables) — 환경별 적용, 브랜치 덮어쓰기, 문제 해결(열어서 확인).
