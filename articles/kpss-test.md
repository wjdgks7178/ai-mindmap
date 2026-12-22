# KPSS 단위근 검정

> 시계열이 정상(또는 추세 정상)이라는 귀무가설을 검정하는 단위근 검정. p값이 작으면 정상이 아니라고 보고 차분한다. ARIMA 차분 횟수 d를 정할 때 쓴다.

## 쉽게 말하면
"이 강물의 평균 수위가 변하지 않는다"가 기본 가정이고, 증거가 뚜렷해야 그 가정을 버린다. 대부분의 단위근 검정(ADF)은 반대로 "수위가 계속 떠돈다"를 기본 가정으로 둔다. KPSS는 정상 쪽을 기본값으로 둔 검정이다.

## 자세히
(FPP3 9.1·9.7 기준)
- **귀무가설: 정상**. p값이 작으면(예: 0.05 미만) 귀무 기각 → 비정상 → 차분이 필요하다.
- **d 정하기**: Hyndman-Khandakar는 KPSS를 반복해 d를 0~2 사이에서 정한다([Hyndman-Khandakar](#hyndman-khandakar)). fable에선 `unitroot_ndiffs()`.
- **ADF와의 방향 차이**: ADF는 귀무가 "단위근(비정상)", KPSS는 "정상"이다. 두 검정을 함께 써 서로 확인하기도 한다(해석).
- d가 정해지면 같은 d 안에서만 [AICc](#aicc)로 p·q를 비교한다.

## 그림으로 보기
```mermaid
flowchart TD
    S["시계열"] --> K["KPSS 검정"]
    K --> Q{"p < 0.05 ?"}
    Q -->|"예: 비정상"| D["차분 후 다시 검정"]
    Q -->|"아니오: 정상으로 간주"| O["이 d 사용"]
    D --> K
```
```mermaid
flowchart LR
    H0["귀무: 정상"] --- H1["대립: 단위근 있음"]
```

## 예시
```r
global_economy |> features(Population, unitroot_kpss)
global_economy |> features(Population, unitroot_ndiffs)
```
```python
from statsmodels.tsa.stattools import kpss
stat, p, lags, crit = kpss(y, regression="c")
```

## 헷갈리는 것과 비교
| 개념 | 귀무가설 |
|---|---|
| KPSS | 정상 |
| ADF | 단위근(비정상) |
| [Ljung-Box](#ljung-box-test-arima) | 잔차 무상관(백색 잡음) |

## 더 읽을거리
- [FPP3 9.1 Stationarity and differencing](https://otexts.com/fpp3/stationarity.html) — 단위근 검정 소개.
- [FPP3 9.7 ARIMA modelling in fable](https://otexts.com/fpp3/arima-r.html) — KPSS로 d 결정.
