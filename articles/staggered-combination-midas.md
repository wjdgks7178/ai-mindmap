# 엇갈린 결합 MIDAS

> 지표마다 따로 MIDAS 회귀를 돌려 "지표별 예측"을 얻은 뒤, 설문(soft)과 실물(hard) 신호를 두 단계로 합쳐 최종 예측을 내는 방법. 영국은행(Bank of England)이 분기 GDP를 현재 시점에서 예측(nowcast)하는 데 쓰는 SC-MIDAS(Macro Technical Paper No. 2, 2025.6)가 대표다.

## 쉽게 말하면
날씨를 맞히려고 여러 사람에게 묻는다. 어떤 이는 동네 습도계(설문처럼 빠르고 매끈하지만 서로 비슷한 말을 함), 어떤 이는 어제 실제 강수량(실물처럼 정확하지만 늦게 도착)을 알려 준다. 모두를 한 회귀에 넣으면 자기들끼리 겹쳐서 헷갈린다. 그래서 **사람마다 따로 예측을 받고**, 비슷한 사람끼리 먼저 묶어 한 의견으로 만든 뒤, 마지막에 "습도계 팀 vs 강수량 팀"의 비중을 정한다. 시간이 지나 강수량이 도착하면 그쪽 비중이 자동으로 커진다.

## 자세히
(확인: Bank of England Macro Technical Paper No. 2 본문 직접 읽음, 2026-12.)
- **두 단계 구조**: ① 지표마다 **개별 MIDAS 회귀** → 독립적인 신호들. ② **엇갈린 결합(staggered combination)** 두 단계로 합침.
- **① 회귀 단계**: 월별 GDP(hard)에는 제한 없는 MIDAS를 선호한다(월→분기 합산이라는 시간 집계 관계를 잘 담는다). 설문 9개(soft)에는 제한 있는 알몬 가중치를 주로 쓴다(절약·계산 용이). 월별 GDP는 40일 시차로 발표되고 잡음이 크며, 설문은 빠르고 매끈하지만 서로 공선성이 높다.
- **② 결합 단계**: 먼저 설문 예측들을 **RMSE 기반 가중**으로 하나의 "soft" 값으로 묶는다(공선성 때문에 견고한 방식). 그다음 soft와 hard를 **OLS로 추정한 가중치**로 합쳐 "full" 예측을 낸다(독립 정보가 충분해서 가능).
- **릴리스 주기마다 재추정**: 새 자료가 나오는 단계마다 모든 회귀와 결합 가중치를 다시 추정한다. 실시간 빈티지 자료로 추정·평가한다.
- **결과**: 2005~19 실시간 표본 외 검정에서 RMSE가 180일 전 약 0.4%p, 90일 전 0.3%p, 30일 전 0.1%p로 줄었다. 가중치는 초기엔 설문에 전부, 이후 최대 90%까지 월별 GDP로 이동한다. full은 hard·soft 각각보다 나쁘지 않았다(Bates-Granger 결합 결과와 일치).
- **왜 만들었나**: ONS의 "월별 GDP" 도입(2018) 뒤, 이전 3모형 체계는 발표마다 직원이 모형 가중치를 수작업으로 고쳐야 했다.

## 그림으로 보기
```mermaid
flowchart TD
  H["월별 GDP hard<br/>제한 없는 MIDAS"] --> HS["hard 신호"]
  S1["설문 1 알몬 MIDAS"] --> RW["RMSE 가중 결합"]
  S2["설문 2 ... 9"] --> RW
  RW --> SS["soft 신호"]
  HS --> OLS["OLS 가중 결합"]
  SS --> OLS
  OLS --> F["full 분기 GDP nowcast"]
```
```mermaid
sequenceDiagram
  participant 설문
  participant 월GDP
  participant 모형
  설문->>모형: 180일 전 도착
  모형-->>모형: 가중치 거의 전부 설문
  월GDP->>모형: 월 1, 2 발표
  모형-->>모형: 재추정 후 월GDP 비중 최대 90%
```

## 예시
경제팀이 이번 분기 GDP를 맞히려 한다. 분기 중반엔 기업 심리 설문만 있어서 설문 위주로 예측하고, 월별 GDP 두 달이 공개된 30일 전에는 거의 월별 GDP가 예측을 정한다. 정책위원은 개별 설문 예측, soft, hard, full 네 층을 모두 볼 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SC-MIDAS | 지표별 회귀 후 soft/hard 두 단계 결합 |
| 풀링 MIDAS | 모든 지표를 대칭으로 한 번에 결합 |
| [불규칙한 최근 결측](#ragged-edge-data) | 이 방법이 푸는 문제 |
| [MIDAS 회귀](#midas-regression) | 1단계에 쓰이는 기본 도구 |
| [제한 없는 MIDAS](#unrestricted-midas) | 월별 GDP에 쓰이는 형태 |

## 더 읽을거리
- [Nowcasting GDP at the Bank of England: a Staggered-Combination MIDAS approach (Moreira, 2025)](https://www.bankofengland.co.uk/-/media/boe/files/macro-technical-paper/2025/nowcasting-gdp-at-the-bank-of-england-a-staggered-combination-midas-approach.pdf) — 직접 읽음.
- [Banbura 외 Now-casting and the real-time data flow](https://dipot.ulb.ac.be/dspace/bitstream/2013/125192/1/2012-026-BANBURA_GIANNONE_MODUGNO_REICHLIN-nowcasting.pdf) — 불규칙한 끝의 배경(검색으로 확인).
