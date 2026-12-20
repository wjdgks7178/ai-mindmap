# 드리프트 방법

> 마지막 관측값에서 시작해, 과거 평균 변화량만큼 일정하게 오르거나 내려가는 직선으로 예측하는 기준선. 표류가 있는 랜덤 워크의 예측이다.

## 쉽게 말하면
등산로 입구(첫 값)와 지금 위치(마지막 값)를 직선으로 이으면 "한 걸음당 평균 몇 m 올랐는지"가 나온다. 앞으로도 그 속도로 계속 올라간다고 가정해 다음 위치를 말하는 것이 드리프트 방법이다. 나이브 예측이 "제자리 대기"라면 드리프트는 "원래 가던 속도로 계속 가기"다.

## 자세히
(FPP3, Nixtla statsforecast 문서 기준)
- **공식**: ŷ_{T+h|T} = y_T + h · (y_T − y_1)/(T−1). 분수 부분이 **첫 값과 마지막 값을 잇는 직선의 기울기**(평균 변화량)다.
- **예측 불확실성**: 표준편차 σ̂·√(h(1 + h/(T−1))). 나이브의 σ̂√h보다 약간 넓다(기울기 추정 불확실성이 더해짐).
- **모델 관점**: y_t = c + y_{t−1} + ε_t 인 랜덤 워크에서 c를 평균 변화량으로 추정한 것이다. ARIMA(0,1,0)에 상수를 둔 형태와 같다([랜덤 워크 예측](#random-walk-forecast), [ARIMA](#arima-classical-forecast)).
- **구현**: statsforecast에서는 `RandomWalkWithDrift`(기본 별칭 `RWD`)로 제공되며, `Naive`, `SeasonalNaive(season_length=…)`, `HistoricAverage`와 같은 fit/predict/forecast 인터페이스를 쓴다.
- **주의(해석)**: 중간에 추세가 꺾여도 첫 값과 끝 값만 보기 때문에 반응하지 못한다. 먼 미래로 갈수록 직선이 비현실적으로 커질 수 있다. 그래서 어디까지나 기준선으로 쓴다([기준선 먼저 원칙](#benchmark-first-principle)).

## 그림으로 보기
```mermaid
flowchart LR
    A["첫 값 y1"] --> C["평균 변화 = (yT - y1)/(T-1)"]
    B["마지막 값 yT"] --> C
    C --> D["yT에서 h칸 뒤: yT + h × 평균 변화"]
```
```mermaid
flowchart TD
    N["나이브: 평평한 선"] --> X["추세 없음 가정"]
    M["드리프트: 기울어진 직선"] --> Y["추세 지속 가정"]
    S["계절 나이브: 작년 같은 달"] --> Z["계절 반복 가정"]
```

## 예시
월 가입자가 1월 1,000명, 12월 1,550명이었다면 평균 변화는 (1550−1000)/11 = 50명/월. 내년 1월(h=1) 예측은 1,550 + 50 = 1,600명, 3월(h=3)은 1,700명이다. 만약 나이브라면 둘 다 1,550이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 드리프트 | 첫-끝 기울기만큼 직선 연장 |
| 나이브 | 마지막 값 고정 |
| 선형 회귀 추세 | 모든 점에 직선을 최소제곱으로 적합 (중간 점도 사용) |
| 지수평활 추세(Holt) | 최근 데이터 비중이 큰 추세 |

## 더 읽을거리
- [FPP3: Some simple forecasting methods](https://otexts.com/fpp3/simple-methods.html) — 드리프트 공식과 예측 표준편차.
- [Nixtla statsforecast 모델 문서](https://nixtlaverse.nixtla.io/statsforecast/src/core/models.html) — RandomWalkWithDrift 설명.
