# Monash 예측 아카이브

> 여러 도메인의 공개 시계열 데이터셋을 모아 둔 **예측 벤치마크 저장소**. 모델 간 공정 비교와 제로샷 평가에 쓰인다.

## 쉽게 말하면
모든 선수가 같은 코스에서 달려야 기록을 비교할 수 있다. Monash 아카이브는 시계열 예측 모델들의 "공용 육상 트랙"이다.

## 자세히
- **출처**: Monash Time Series Forecasting Archive 논문(arXiv 2105.06643). 초록 기준 공개 데이터셋 **20개**(논문 초록 표기)를 모았고 빈도·길이·결측 유무가 다양하며 특징 분석을 곁들였다. 표준 기준선 방법을 8개 오차 지표로 평가했다.
- **TimesFM의 사용**: 블로그에 따르면 제로샷 TimesFM이 Monash에서 scaled MAE 기준으로 최근 딥러닝 모델 등 대부분의 지도 학습 방법을 앞섰고, GPT-3.5 기반 제로샷 llmtime보다도 좋았다(Google 측 주장).
- **주의**: 아카이브가 사전학습 코퍼스와 겹치는지 확인해야 한다([벤치마크 누수](#benchmark-leakage-forecasting)).

## 그림으로 보기
```mermaid
flowchart LR
    D["공개 데이터셋 모음"] --> A["Monash 아카이브"] --> M["여러 모델 평가"] --> R["지표 비교 (scaled MAE 등)"]
```
```mermaid
flowchart TD
    B["기준선: ETS·ARIMA 등"] --> C["새 모델 비교"]
```

## 예시
새 모델을 만들면 Monash 데이터셋들에서 같은 분할·지표로 돌려 표로 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Monash 아카이브 | 예측 데이터 모음 |
| M4·M5 대회 | 대회용 데이터와 순위 |
| [제로샷 예측](#zero-shot-forecasting-chronos) | 평가 방식 |

## 더 읽을거리
- [Monash Time Series Forecasting Archive (arXiv 2105.06643)](https://arxiv.org/abs/2105.06643) — 아카이브 소개.
- [Google Research 블로그](https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/) — Monash 결과.
