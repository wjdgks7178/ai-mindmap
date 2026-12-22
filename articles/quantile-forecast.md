# 분위수 예측

> 평균과 정규분포 가정 대신 **여러 분위수(예: 10%, 50%, 90%)를 모델이 직접 예측**하는 방법. 구간·비대칭 분포를 그대로 표현한다.

## 쉽게 말하면
"내일 판매는 평균 100개"가 아니라 "10번 중 1번은 80개 이하, 절반은 100개 이하, 9번은 130개 이하"라고 말하는 예측이다. 재고를 정할 때 바로 쓸 수 있다.

## 자세히
- **학습 손실**: 분위수마다 [핀볼 손실](#pinball-loss)을 최소화한다(p=0.5는 절대오차). 분위수 p>0.5는 과소 예측을 더 크게 벌한다(FPP3 5.9).
- **정규 가정 구간과의 차이**: 정규 공식 구간은 ŷ ± 1.96σ̂_h처럼 대칭이다(FPP3 5.5). 분위수 예측은 비대칭 분포도 표현한다. 부트스트랩 구간([부트스트랩 예측 구간](#bootstrap-prediction-interval))도 비대칭이 가능하지만 시뮬레이션이 필요하다.
- **모델**: 분위수 회귀(LightGBM 등), 심층 모델. 시계열 파운데이션 모델 Chronos-Bolt는 여러 미래 스텝의 분위수를 한 번에 출력한다(README).
- **평가**: 분위수별 핀볼 손실, 평균하면 [CRPS](#crps), 구간은 [Winkler](#winkler-score)와 커버리지.
- **주의(해석)**: 분위수들이 독립 예측이면 **교차**(10% 값이 50% 값보다 큼)가 생길 수 있어 정렬·제약이 필요.

## 그림으로 보기
```mermaid
flowchart LR
    X["입력"] --> M["모델"] --> Q10["q10"]
    M --> Q50["q50"]
    M --> Q90["q90"]
    Q10 --> I["80% 예측 구간 [q10, q90]"]
    Q90 --> I
```
```mermaid
flowchart TD
    L["분위수별 핀볼 손실 합"] --> T["학습"]
```

## 예시
```python
import lightgbm as lgb
m90 = lgb.LGBMRegressor(objective="quantile", alpha=0.9).fit(X, y)
m10 = lgb.LGBMRegressor(objective="quantile", alpha=0.1).fit(X, y)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 분위수 예측 | 분위수를 직접 예측 |
| 정규 가정 구간 | 평균 ± 배수×σ |
| 부트스트랩 구간 | 시뮬레이션 백분위수 |

## 더 읽을거리
- [FPP3 5.9 Evaluating distributional forecast accuracy](https://otexts.com/fpp3/distaccuracy.html) — 분위수 점수.
- [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) — 분위수 직접 출력 모델.
