# Scaled MAE (MASE)

> 예측 오차를 **"단순한 기준 예측(naïve)이 학습 구간에서 낸 평균 오차"로 나눈** 값. 단위가 사라져서 서로 다른 시계열의 오차를 비교·평균할 수 있고, 1보다 작으면 기준선보다 낫다는 뜻이다.

## 쉽게 말하면
시험 점수를 "반 평균 대비"로 말하면 과목이 달라도 비교된다. MASE도 같다. 어떤 시계열은 값이 수천, 어떤 것은 0.01이라 오차 숫자를 그냥 비교할 수 없는데, "아무 생각 없이 어제 값을 그대로 쓰는 방법이 보통 얼마나 틀리는가"로 나누면 모두 같은 자가 된다.

## 자세히
(Hyndman·Athanasopoulos, 《Forecasting: Principles and Practice》3판의 정확도 절을 열어 확인)
- **비계절**: q = e / [ (1/(T−1)) Σ |y_t − y_{t−1}| ] (분모 = 학습 구간 naïve의 평균 절대 오차)
- **계절(주기 m)**: 분모를 (1/(T−m)) Σ |y_t − y_{t−m}| 로 바꾼다(계절 naïve 기준).
- **MASE = mean(|q|)**, **RMSSE = √mean(q²)**(분모는 제곱 오차 버전). RMSSE는 큰 오차에 더 큰 벌을 준다.
- **해석**: 1 미만이면 학습 구간 naïve보다 낫고, 1 초과면 못하다. 책의 예: 호주 분기 맥주 생산에서 계절 naïve MASE 0.94(평균 2.44, naïve 4.01, 드리프트 4.12), 구글 주가에서는 naïve가 5.67로 최선.
- **MAPE의 문제**: 값이 0이면 정의 불가, 0 근처에서 폭발, 의미 있는 0이 필요(섭씨 온도엔 부적절), 음의 오차를 더 벌함. sMAPE도 문제가 남아 책은 권하지 않는다.
- **기준선 대비 점수와의 관계(해석)**: Chronos·GIFT-Eval 같은 파운데이션 모델 표는 MASE를 Seasonal Naive 값으로 다시 나눠 기하평균하는 "상대 점수"를 쓴다([장기 예측](#long-horizon-forecasting)의 벤치마크 읽기와 함께 보라).
- **주의**: 분모가 0에 가까운 상수 시계열은 불안정하다(해석). 간헐 수요에는 RMSSE가 쓰이기도 한다(M5, 해석).

## 그림으로 보기
```mermaid
flowchart LR
    A["예측 오차 e"] --> D["나누기"]
    B["학습 구간 naïve 평균 오차"] --> D
    D --> C["스케일 오차 q"]
    C --> E["절대값 평균 = MASE"]
```
```mermaid
flowchart TD
    V{"MASE 값"} --> L["1 미만: naïve보다 낫다"]
    V --> G["1 초과: naïve보다 못하다"]
```

## 예시
```python
import numpy as np
train = np.array([10,12,11,13,14,13,15.])
scale = np.mean(np.abs(np.diff(train)))   # 1.5
y, f = np.array([16,15.]), np.array([15,16.])
mase = np.mean(np.abs(y-f)) / scale       # 0.667
```
직접 실행해 확인한 결과: 분모 1.5, MASE 0.667(<1이므로 naïve보다 낫다).

## 헷갈리는 것과 비교
| 지표 | 특징 |
|---|---|
| MAE | 단위 의존, 시계열 간 비교 불가 |
| MAPE | 백분율, 0 근처 불안정 |
| MASE | 기준선 대비 스케일 오차, 비교 가능 |
| RMSSE | 제곱 오차 버전, 큰 오차에 민감 |

## 더 읽을거리
- [FPP3 — Evaluating point forecast accuracy](https://otexts.com/fpp3/accuracy.html) — MASE·RMSSE 정의와 예시(본문 확인).
