# Hyndman-Khandakar 알고리즘

> ARIMA 차수(p, d, q)를 자동으로 고르는 절차. KPSS 검정으로 차분 횟수 d를 정하고, 그 위에서 AICc를 최소화하도록 p·q를 단계적으로 탐색한다. R의 `auto.arima`·`fable::ARIMA()`가 쓴다.

## 쉽게 말하면
옷 가게에서 사이즈를 고를 때 먼저 "상의냐 하의냐"(d)를 정한 뒤, 후보 네 벌을 입어 보고 가장 잘 맞는 것에서 한 치수씩 위아래로 바꿔 보며 더 나은 게 없을 때까지 고른다. 모든 옷을 다 입어 보지는 않는다(단계적 탐색).

## 자세히
(FPP3 9.7 기준)
1. **d 결정**: KPSS 검정을 반복해 0 ≤ d ≤ 2로 정한다. KPSS의 귀무가설은 "정상"이라 p값이 작으면(예: 0.05 미만) 차분이 필요하다([KPSS 검정](#kpss-test)).
2. **시작 모형 4개**: ARIMA(0,d,0), (2,d,2), (1,d,0), (0,d,1). 상수는 d=2가 아니면 포함, d ≤ 1이면 상수 없는 (0,d,0)도 적합한다.
3. **AICc 최소 모형을 현재 모형**으로 한다([AICc](#aicc)).
4. **변형 탐색**: p·q를 ±1 하거나 상수를 넣고 빼 본다. AICc가 더 낮으면 현재 모형을 교체하고, 더 나은 게 없을 때까지 반복한다.
- **특징**: 전수 탐색이 아니라 단계적(stepwise)이며, 더 좋은 모형을 찾는 즉시 갈아탄다. `stepwise=FALSE`, `approximation=FALSE`로 탐색을 넓힐 수 있다.
- **한계**: 이 알고리즘은 모형 식별·추정 단계(교재의 3~5단계)만 한다. **잔차 진단은 사람이 따로 해야 한다**([Ljung-Box 검정](#ljung-box-test-arima)).

## 그림으로 보기
```mermaid
flowchart TD
    A["KPSS로 d 결정"] --> B["시작 모형 4개 적합"]
    B --> C["AICc 최소 = 현재 모형"]
    C --> D["p·q ±1, 상수 변형"]
    D --> E{"AICc 더 낮은가?"}
    E -->|"예"| C
    E -->|"아니오"| F["최종 모형 → 잔차 진단"]
```
```mermaid
flowchart LR
    S1["(0,d,0)"] --- S2["(2,d,2)"]
    S3["(1,d,0)"] --- S4["(0,d,1)"]
```

## 예시
```r
library(fable)
fit <- global_economy |> filter(Code == "EGY") |> model(ARIMA(Exports))
report(fit)
```
```python
# Python 대응: pmdarima
import pmdarima as pm
m = pm.auto_arima(y, seasonal=False, stepwise=True, information_criterion="aicc")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Hyndman-Khandakar | d는 KPSS, p·q는 AICc 단계 탐색 |
| ACF·PACF 눈으로 읽기 | 순수 AR·MA에만 도움 |
| 전수 탐색 | 모든 조합 비교(느림) |

## 더 읽을거리
- [FPP3 9.7 ARIMA modelling in fable](https://otexts.com/fpp3/arima-r.html) — 알고리즘 단계.
- [FPP3 9.5 Estimation and order selection](https://otexts.com/fpp3/arima-estimation.html) — AIC·AICc·BIC.
