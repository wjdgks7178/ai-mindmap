# ARIMA 차수 선택

> ARIMA(p,d,q)의 p(자기회귀 차수), d(차분 횟수), q(이동평균 차수)를 정하는 방법. d는 단위근 검정으로, p·q는 AICc가 가장 낮은 모델을 찾는 탐색이나 ACF/PACF 그림으로 고른다.

## 쉽게 말하면
요리 레시피에서 "소금 몇 스푼, 간장 몇 스푼"을 정하는 일이다. 먼저 재료 손질(차분)을 하고, 그다음 몇 가지 조합을 만들어 보고 점수(AICc)가 가장 좋은 조합을 고른다. 점수에는 "너무 복잡한 조합에는 벌점"이 들어 있다.

## 자세히
(FPP3 "ARIMA modelling in R" 기준)
- **Hyndman-Khandakar 알고리즘(fable의 `ARIMA()`)**:
  1. 반복 KPSS 단위근 검정으로 **d(0~2)**를 정한다. 계절 차분 D는 `unitroot_nsdiffs()`.
  2. ARIMA(0,d,0), (2,d,2), (1,d,0), (0,d,1)을 적합(d=2가 아니면 상수 포함, d≤1이면 상수 없는 (0,d,0)도). **AICc가 가장 낮은 모델**이 "현재 모델".
  3. p나 q를 ±1 바꾸고 상수를 넣거나 빼며 이웃을 탐색해 AICc가 더 낮으면 현재 모델을 교체.
  4. 더 낮은 AICc가 없을 때까지 3을 반복.
  - 기본은 단계적(stepwise) 근사 탐색이며, `stepwise=FALSE, approximation=FALSE`로 더 넓게 찾는다.
- **AICc**: 소표본 보정이 있는 AIC. p, q 선택에 쓰고 **d 선택에는 쓰지 않는다** — 차분이 모델링 대상 데이터를 바꿔 AICc를 비교할 수 없기 때문이다.
- **ACF/PACF 지침(차분 후 데이터)**: ARIMA(p,d,0)는 ACF가 지수/사인 감쇠하고 PACF가 lag p에서 유의한 스파이크 후 끊긴다. ARIMA(0,d,q)는 PACF가 감쇠하고 ACF가 lag q에서 끊긴다. p, q가 모두 양수면 그림으로 차수를 못 정한다.
- **예(중앙아프리카공화국 수출)**: 1차 차분 후 정상처럼 보임. PACF → AR(2) 후보 (2,1,0), ACF → MA(3) 후보 (0,1,3). 단계 탐색 (2,1,2)는 AICc가 가장 높았고 전수 탐색의 (3,1,0)이 가장 낮았다(차이는 작음). 잔차 Ljung-Box p=0.569로 백색 잡음과 일치. 예측은 랜덤 워크와 비슷하지만 예측 구간은 더 좁았다.
- **관련**: [AR·MA 항](#ar-ma-terms), [차분](#differencing), [기준선 먼저 원칙](#benchmark-first-principle).

## 그림으로 보기
```mermaid
flowchart TD
    A["시계열"] --> B["KPSS로 차분 횟수 d 결정"]
    B --> C["시작 모델 4개 적합, AICc 최저를 현재 모델로"]
    C --> D["p, q를 ±1 이동하며 이웃 탐색"]
    D --> E{"AICc 더 낮은 모델?"}
    E -->|"예"| C2["현재 모델 교체"] --> D
    E -->|"아니오"| F["잔차 검사 후 채택"]
```
```mermaid
flowchart LR
    G1["PACF가 lag p에서 끊김"] --> G2["AR(p) 후보"]
    H1["ACF가 lag q에서 끊김"] --> H2["MA(q) 후보"]
```

## 예시
월별 수출액이 1차 차분 후 정상이라면 d=1. PACF가 lag 2에서 끊기면 ARIMA(2,1,0)을 후보로 하고, 자동 탐색이 ARIMA(3,1,0)을 제안하면 AICc를 비교한 뒤 잔차의 Ljung-Box 검정이 통과하는 모델을 고른다. 최종적으로 나이브 기준선과 [MASE](#mase-scaled-error)로 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AICc | 정보 기준, p·q 비교용 (낮을수록 좋음) |
| ACF/PACF 그림 | 사람이 후보 차수를 짐작 |
| 단위근 검정(KPSS) | d 결정용 |
| Ljung-Box | 잔차가 백색 잡음인지 검정 |

## 더 읽을거리
- [FPP3: ARIMA modelling in R](https://otexts.com/fpp3/arima-r.html) — Hyndman-Khandakar 알고리즘, AICc, ACF/PACF 지침, 예.
- [FPP3: Stationarity and differencing](https://otexts.com/fpp3/stationarity.html) — d 결정의 배경.
