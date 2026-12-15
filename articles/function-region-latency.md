# 함수 지역과 지연

> 서버리스 함수가 **어느 지역(region)에서 실행되느냐**는, 그 함수가 부르는 **DB·외부 API와의 거리**를 정해 응답 시간(지연, latency)에 직접 영향을 준다. 데이터 가까이에 함수를 두는 것이 기본 원칙이다.

## 쉽게 말하면
식당 주방(함수)과 식재료 창고(DB)가 서울과 부산에 떨어져 있으면, 요리할 때마다 왕복으로 재료를 가져와야 한다. 손님(사용자)이 어디 있든 주방은 창고 옆에 두는 편이 빠르다. 정적 파일은 손님 근처 CDN이 따로 맡는다.

## 자세히
(Vercel 공식 "Configuring regions for Vercel Functions", 갱신 2026-08-11 확인 — 벤더 문서)
- **정적 vs 동적**: 정적 콘텐츠(HTML·CSS·JS)는 CDN에 캐시되어 **사용자와 가까운 지역**에서 제공. 함수는 **지정한 지역**에서 실행된다.
- **원칙**: "함수와 데이터 소스 사이의 물리적 거리가 지연에 영향". 그래서 함수를 **DB 등 데이터 소스 가까이**에 둔다. 외부 서비스와 먼 지역을 고르면 지연이 늘어나므로 **서비스에 가까운 지역만** 선택하라고 문서가 권한다.
- **기본값**: 새 프로젝트의 함수 기본 지역은 미국 워싱턴 D.C.(`iad1`) — 외부 데이터 소스가 미국 동부에 많기 때문(문서 설명). 한국 사용자가 많고 DB가 서울에 있으면 맞는 지역으로 바꿔야 한다.
- **설정 방법**: 대시보드 Settings → Functions → Function Regions, `vercel.json`의 `"regions": ["sfo1"]`, CLI `vercel --regions sfo1`, 함수별 `functions` 속성으로 개별 지정.
- **플랜 제한**(문서 표): Hobby는 단일 지역, Pro 5개 지역, Enterprise는 전체. 허용 수를 넘기면 빌드 전에 배포가 실패. (Fluid compute 문서에는 Pro 최대 3곳이라고 적혀 있어 문서 간 차이가 있으니 최신 표를 확인.)
- **장애 대응**: 기본으로 가용 영역(AZ) 중복. Enterprise는 `functionFailoverRegions`로 장애 시 다른 지역 지정(기본 지역과 달라야 함).
- **AI 앱 팁**(일반 지식): LLM API·벡터 DB가 어디 있는지 먼저 확인하고, 한 요청이 DB를 여러 번 왕복하면 지연이 곱으로 늘어난다 → 지역을 맞추거나 쿼리를 합친다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 (서울)"] --> CDN["CDN: 정적 파일, 가까운 곳"]
  U --> FN["함수 (iad1: 미국 동부)"]
  FN --> DB["DB (서울)"]
  FN -.->|"먼 거리: 왕복마다 지연"| DB
```
```mermaid
flowchart TD
  A["DB 위치 확인"] --> B["함수 지역을 DB 근처로 설정"]
  B --> C["왕복 횟수 줄이기"]
  C --> D["지연 측정 후 조정"]
```

## 예시
```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "regions": ["icn1"],
  "functions": { "api/eu-data.js": { "regions": ["cdg1"] } }
}
```
- `icn1`(서울) 같은 지역 코드는 Vercel 지역 목록 문서에서 확인한다(이 글에서는 목록을 직접 열지 않음).
- DB가 서울인데 함수가 `iad1`이면 쿼리 3번에 왕복 지연이 3배로 쌓인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CDN 위치 | 정적 파일을 **사용자 가까이** |
| 함수 지역 | 동적 코드를 **데이터 가까이** |
| 멀티 리전 | 여러 지역에 배포, 비용·일관성 고려 |
| [Fluid compute](#fluid-compute) | 같은 인스턴스에서 동시 처리, 지역과 별개 |
| [서버리스 함수](#serverless-functions) | 상위 개념 |

## 더 읽을거리
- [Configuring regions for Vercel Functions (Vercel Docs)](https://vercel.com/docs/functions/configuring-functions/region) — 기본값·설정·제한.
