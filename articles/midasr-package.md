# midasr 패키지

> MIDAS 회귀(혼합 빈도 자료 회귀)를 R에서 추정·모형 선택·예측까지 해 주는 패키지. Zemlys-Balevičius와 Kvedaras가 만들었고, CRAN 최신판은 0.9(2025-04-07)다.

## 쉽게 말하면
월별·일별 지표로 분기 수치를 맞히고 싶을 때, 가중치 모양 고르기·시차 개수 정하기·추정·예측을 한 도구상자에 모아 둔 R 공구함이다. 수식을 직접 짜지 않고 `y ~ mls(x, 0:7, 4, nealmon)`처럼 **공식 한 줄**로 "x를 4배 빈도로 8시차, 지수 알몬 가중치로 묶어라"라고 쓴다.

## 자세히
(확인: CRAN 패키지 페이지, midasr 소개 논문 본문을 PDF에서 추출해 직접 읽음, 2026-12.)
- **핵심 함수**: `midas_r`(제한 있는 MIDAS를 비선형 최소제곱 NLS로 추정), `midas_u`(제한 없는 U-MIDAS, 일반 OLS), `mls`·`fmls`·`dmls`(고빈도 변수를 시차 행렬로 바꾸는 도우미). `mls(x, k, m)`의 k는 시차 번호, m은 빈도 비.
- **가중치 함수**: 표준 목록에서 고르거나(`nealmon` 지수 알몬, `nbeta` 베타 등) 사용자 R 함수로 직접 만든다. 변수마다 시차 길이와 가중치 종류를 다르게 줄 수 있다.
- **시작값이 모수 개수를 정한다**: `start = list(x = c(1,-0.5), z = c(2,0.5,-0.1))`처럼 제한을 두는 변수마다 시작값을 준다. 그 길이가 곧 가중치 모수 개수다.
- **추정**: 기본 `optim`, 필요하면 `nls` 등 다른 최적화도 고른다. 오차가 구형이 아닐 때는 `sandwich` 패키지의 HAC 표준오차.
- **모형 선택·검정**: `midas_r_ic_table`·`amidas_table`로 AIC·BIC 기준 표를 만든다. `hAh.test`로 가중치 제약이 맞는지 검정한다.
- **예측**: 직접 방식 h-단계 예측, 예측 결합(`select_forecasts` 포함) 지원.
- **의존**: sandwich, optimx, quantreg 등. 별도 vignette 목록은 CRAN 페이지에 없다.

## 그림으로 보기
```mermaid
flowchart TD
  D["고빈도 x, 저빈도 y"] --> M["mls / fmls: 시차 행렬"]
  M --> R["midas_r: NLS 추정"]
  M --> U["midas_u: 제한 없는 OLS"]
  W["가중치 함수<br/>nealmon, nbeta, 사용자 정의"] --> R
  R --> S["midas_r_ic_table: AIC·BIC 선택"]
  R --> T["hAh.test: 제약 검정"]
  R --> F["forecast: 직접 예측"]
```
```mermaid
sequenceDiagram
  participant 나
  participant midasr
  나->>midasr: 공식 y ~ mls(x,0:7,4,nealmon)
  나->>midasr: start 시작값
  midasr-->>나: 가중치 모수 추정과 표준오차
  나->>midasr: forecast
```

## 예시
```r
library(midasr)
eq <- midas_r(y ~ trend + mls(x, 0:7, 4, nealmon),
              start = list(x = c(1, -0.5)))
summary(eq)
```
분기 y를 월·주 단위 x 8시차로 설명하는 예(소개 논문 형태를 줄인 것, 실행은 하지 않음).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `midas_r` | 가중치 제약 + NLS |
| `midas_u` | 제약 없음, 시차마다 계수([제한 없는 MIDAS](#unrestricted-midas)) |
| [MIDAS 회귀](#midas-regression) | 방법론 자체, midasr은 R 구현 |
| [베타 가중치](#beta-lag-weights) | 이 패키지가 제공하는 가중치 중 하나 |

## 더 읽을거리
- [midasr CRAN 페이지](https://cran.r-project.org/web/packages/midasr/index.html) — 버전·의존성(직접 읽음).
- [Mixed Frequency Data Sampling Regression Models: The R Package midasr](https://pdfs.semanticscholar.org/b120/c176dfeeed1f592290351f655bc2e0d927e6.pdf) — 함수·예시(PDF 텍스트 추출로 직접 읽음).
- [midasr 참조 매뉴얼](https://cran.uni-muenster.de/web/packages/midasr/refman/midasr.html) — `nbeta`·`mls` 사용법(직접 읽음).
