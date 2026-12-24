# 표본 기반 CRPS 근사

> 예측이 수식이 아니라 **샘플 경로(앙상블) M개**로 주어질 때, 관측 y와의 평균 거리에서 샘플끼리의 평균 거리 절반을 빼서 CRPS를 근사한다. 샘플이 적으면 그냥 근사식은 점수를 **크게** 나오게 하는 편향이 있고, 이를 고친 것이 "fair CRPS"다.

## 쉽게 말하면
일기예보가 확률분포 공식 대신 "시뮬레이션 20번 돌린 결과 20개"로 오는 경우다. 점수는 두 가지를 본다: 시뮬레이션들이 실제값에 얼마나 가까운가, 그리고 시뮬레이션들이 서로 얼마나 흩어져 있는가(자신 없는 예보인가). 20번만 돌렸다면 흩어짐을 실제보다 작게 보게 되어 점수가 약간 불리해진다.

## 자세히
- **표본 근사식**: 샘플 x₁…x_M, 관측 y일 때
  CRPS ≈ (1/M)·Σ|xₘ − y| − (1/(2M²))·Σₘ Σₙ |xₘ − xₙ|
- **Fair CRPS(Ferro 2014)**: 둘째 항의 분모를 M²에서 M(M−1)로 바꾼다(검색으로 확인한 2차 자료 다수가 같은 식). 샘플 수가 작을 때 생기는 체계적 불이익을 없애는 기준으로 쓰인다. 불편성은 샘플이 예측분포에서 무작위로 뽑혔을 때만 성립한다(2차 자료 설명).
- **직접 시뮬레이션**: 정답 분포 N(0,1), 관측 y=0.7, 이론 CRPS = 0.4216(정규분포 닫힌식). 샘플 M개를 300번 반복해 평균:

| 샘플 수 M | 단순 근사 평균 | 표준편차 | fair 평균 |
|---|---|---|---|
| 5 | 0.5386 | 0.273 | 0.4271 |
| 20 | 0.4529 | 0.132 | 0.4247 |
| 100 | 0.4241 | 0.059 | 0.4185 |
| 1000 | 0.4212 | 0.018 | 0.4206 |
| 10000 | 0.4222 | 0.010 | — |

  M=5에서 단순 근사는 이론값보다 28% 높고, fair 버전은 1% 안쪽이다. M이 커지면 둘 다 수렴한다. 단, 표준편차(한 번 계산했을 때의 흔들림)는 M=5에서 0.27로 평균 차이만큼 크다 → **샘플이 적으면 편향 외에 잡음도 크다.**
- **실무 요령(해석)**: ① 샘플 수를 모델 간에 같게 맞춘다 ② 적을 때는 fair 버전을 쓰거나 샘플을 늘린다 ③ 계산량은 M² → 정렬 기반 O(M log M) 공식이 있다. ④ 예측이 분위수로만 주어지면 [핀볼 손실](#pinball-loss)을 평균하는 방식으로 근사한다.

## 그림으로 보기
```mermaid
flowchart LR
    S["샘플 경로 M개"] --> A["관측과의 평균 거리"]
    S --> B["샘플끼리 평균 거리<br/>(흩어짐)"]
    A --> C["CRPS ≈ A − B/2"]
    B --> C
```
```mermaid
flowchart TD
    M["샘플 수 M 작음"] --> X["흩어짐을 작게 봄"]
    X --> Y["단순 근사: 점수 과대"]
    Y --> F["fair CRPS: 분모 M(M−1)"]
```

## 예시
```python
import numpy as np
def crps_samples(x, y, fair=True):
    m = len(x)
    a = np.mean(np.abs(x - y))
    d = np.abs(x[:, None] - x[None, :]).sum()
    b = d / (2*m*(m-1)) if fair else d / (2*m*m)
    return a - b
x = np.random.randn(20)
print(crps_samples(x, 0.7), crps_samples(x, 0.7, fair=False))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 단순 표본 CRPS | 분모 M², 샘플이 적으면 점수 과대 |
| fair CRPS | 분모 M(M−1), 작은 앙상블에서 불편 |
| [CRPS](#crps) | 분포 전체를 평가하는 원래 정의 |
| [CRPS 평균과 스케일](#crps-averaging-scale) | 여러 시리즈 점수를 합칠 때 문제 |

## 더 읽을거리
- [Fair scores for ensemble forecasts (Ferro 2014)](https://www.researchgate.net/publication/259542401_Fair_scores_for_ensemble_forecasts) — fair CRPS 원논문(검색 결과로 존재만 확인, 본문은 못 열었음).
- [Estimation of the CRPS with Limited Information (Zamo & Naveau)](https://link.springer.com/article/10.1007/s11004-017-9709-7) — 작은 앙상블에서의 CRPS 추정 비교(검색 요약 확인).
- [scoringutils 이슈 #1281](https://github.com/epiforecasts/scoringutils/issues/1281) — fair CRPS를 샘플 예측에 추가하자는 논의.
