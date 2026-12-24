# 분산 감소 (CUPED)

> **CUPED**는 A/B 테스트에서 **실험 전에 이미 측정된 지표(같은 사용자의 이전 행동)**를 이용해 결과 지표에서 "사용자 원래 성향 차이"를 빼 주는 방법이다. 효과 추정은 그대로 두고 **분산만 줄여** 더 적은 사용자·더 짧은 기간으로 같은 효과를 검출한다.

## 쉽게 말하면
두 반의 시험 점수를 비교할 때 원래 두 반의 실력 차이가 크면 새 교수법의 효과가 묻힌다. 학기 초 점수(사전 점수)를 알면 "초기 점수 대비 얼마나 올랐나"로 비교할 수 있어 비교가 훨씬 정확해진다.

## 자세히
(Deng, Xu, Kohavi, "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data", WSDM 2013 본문 확인 + 내 시뮬레이션)
- **원리(통제 변수 control variates)**: 결과 Y 대신 Y_cv = Y − θ(X − E[X])를 평균낸다. X는 실험 전 지표(실험 영향 없음). 어떤 상수 θ라도 불편(편향 없음)이다. 분산은 var(Y) + θ²var(X) − 2θ·cov(Y,X)에 비례하고, **θ = cov(Y,X)/var(X)** 일 때 최소가 된다.
- **분산 감소량(논문 식 5)**: var(Y_cv) = var(Y)·(1 − ρ²). ρ는 Y와 X의 상관. 즉 분산이 **ρ²만큼** 줄어든다. 상관이 클수록(실험 전 지표가 결과를 잘 설명할수록) 크다. 최적 θ는 선형 회귀(OLS) 해와 같고 분산은 var(Y)(1 − R²)로도 쓴다. 여러 통제 변수·비선형 조정도 가능하다고 논문이 언급한다.
- **직접 시뮬레이션(사용자 4,000명을 두 군으로, 사전 지표 X ~ Gamma(2,5), 결과 Y = 0.8X + 잡음(sd 4), 3,000회 반복)**: 상관 ρ ≈ 0.817(ρ² = 0.668).

| 실제 효과 | 일반 차이 추정 평균 / sd | CUPED 추정 평균 / sd | 분산 감소 |
|---|---|---|---|
| 0 (효과 없음) | 0.000 / 0.217 | −0.005 / 0.127 | **65%** |
| 평균의 10% 증가 | 0.796 / 0.220 | 0.798 / 0.126 | **67%** |

  두 방식의 평균은 같다(둘 다 불편) 하지만 표준편차는 0.22 → 0.13으로 줄었다. 이론값 ρ² = 66.8%와 일치(65~67%). 분산이 3분의 1로 줄면 같은 정밀도에 필요한 표본이 약 3분의 1이다.
- **주의(해석)**: ① X는 반드시 **실험 전** 값이어야 한다(처치 후 값을 쓰면 효과가 사라진다) ② 사전 데이터가 없는 신규 사용자에게는 적용이 제한적이다 ③ 상관이 낮은 지표(예: 구매 같은 드문 사건)는 이득이 작다 ④ 층화 배정과 함께 쓸 수 있다([층화 분산](#stratified-variance)).

## 그림으로 보기
```mermaid
flowchart LR
    X["실험 전 지표 X"] --> A["Y − θ(X − X̄)"]
    Y["실험 중 지표 Y"] --> A
    A --> D["처치군−대조군 차이"]
    D --> E["같은 효과, 분산 (1−ρ²)배"]
```
```mermaid
flowchart TD
    R["상관 ρ 큼 (0.8)"] --> B["분산 66% 감소"]
    L["상관 ρ 작음 (0.2)"] --> S["분산 4% 감소"]
```

## 예시
```python
import numpy as np
theta = np.cov(y, x)[0, 1] / x.var()          # 실험 전 지표 x와 결과 y
y_cv = y - theta * (x - x.mean())
effect = y_cv[treat == 1].mean() - y_cv[treat == 0].mean()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 A/B 차이 | 사용자 간 성향 차이가 잡음 |
| CUPED | 사전 지표로 잡음 제거(회귀 조정) |
| [층화](#stratified-variance) | 설계 단계에서 균형 배정 |
| 차분의 차분(DiD) | θ = 1로 고정한 특수한 경우 |

## 더 읽을거리
- [Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data (Deng et al., WSDM 2013)](https://exp-platform.com/Documents/2013-02-CUPED-ImprovingSensitivityOfControlledExperiments.pdf) — 통제 변수 θ와 (1−ρ²)(본문 확인).
