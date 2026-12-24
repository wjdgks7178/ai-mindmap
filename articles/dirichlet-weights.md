# Dirichlet 가중치

> **Dirichlet 분포**는 "합이 1인 k개의 가중치"를 무작위로 뽑는 분포다. TSMixup은 여러 시계열을 섞을 때 이 가중치 [λ₁,…,λ_k]를 Dirichlet(α)에서 뽑아 **볼록 결합**(가중치 ≥ 0, 합 = 1)을 만든다. 농도 α가 작으면 한 시계열이 지배하고, 크면 골고루 섞인다.

## 쉽게 말하면
요리에서 재료 3가지를 섞어 합이 100%가 되게 비율을 정한다. 비율을 "무작위로 뽑는 규칙"이 Dirichlet 분포다. α가 작으면 한 재료가 거의 전부를 차지하고(예: 90% 소금), α가 크면 3등분에 가깝다.

## 자세히
(Chronos 논문 arXiv 2403.07815 §TSMixup과 Algorithm 1 본문 확인 + 내 계산)
- **TSMixup(논문)**: 1~K개 시계열을 훈련 데이터셋들에서 무작위로 뽑아(k ~ U{1,K}, 길이 l ~ U{l_min, l_max}) **스케일을 맞춘 뒤** 볼록 결합한다: x̃ = Σᵢ λᵢ · x̃⁽ⁱ⁾. 가중치 [λ₁,…,λ_k]는 **대칭 Dirichlet(α)** 에서 뽑는다. "서로 다른 시계열의 패턴을 결합해 데이터 다양성을 높인다"고 설명한다. 스케일링은 값이 작은 시계열과 큰 시계열이 섞일 때 동등하게 기여하도록 하기 위함이다.
- **논문의 설정(Algorithm 1)**: K = 3, 농도 α = 1.5. 28개 훈련 데이터셋에서 1,000만 개의 TSMixup 증강을 만들어 모델을 학습했고, 이를 합성(GP 기반 KernelSynth) 데이터와 섞어 쓴다.
- **효과(논문 §ablation)**: TSMixup으로 학습한 모델은 **학습에 쓴 도메인(in-domain) 성능은 증강 없는 모델과 비슷하지만 제로샷 성능이 좋아진다**고 보고한다. 이는 훈련 데이터의 다양성을 높였기 때문이라고 해석한다.
- **α의 의미(내가 k=3으로 10만 번 뽑아 계산)**:

| α | 가장 큰 가중치의 평균 | 한 시계열이 0.9 초과 비율 | 유효 시계열 수(1/Σλ²) |
|---|---|---|---|
| 0.1 | 0.891 | 0.66 | 1.26 |
| 1.0 | 0.612 | 0.03 | 2.12 |
| 10 | 0.424 | 0.00 | 2.83 |

  α=1은 단체(simplex) 위의 균등 분포로 셋 중 하나가 지배하는 경우도 흔하다. α=1.5(논문 값)는 α=1보다 조금 더 고르게 섞인다. α가 작을수록 증강 시계열이 원본 하나에 가깝고(다양성↓), 클수록 평균에 가까운 밋밋한 시계열이 된다(개별 패턴 소실).
- **주의(해석)**: 합 1인 볼록 결합이라 섞은 시계열의 진폭이 줄고(상관 낮은 시계열을 평균내면 변동이 상쇄) 계절성이 흐려질 수 있다. 그래서 스케일링과 α·K 선택이 중요하다.

## 그림으로 보기
```mermaid
flowchart LR
    A["시계열 1"] --> S["스케일 맞추기"]
    B["시계열 2"] --> S
    C["시계열 3"] --> S
    D["Dirichlet(α) → λ₁ λ₂ λ₃ (합=1)"] --> M["Σ λᵢ · 시계열ᵢ"]
    S --> M
    M --> O["새 합성 시계열"]
```
```mermaid
flowchart TD
    L["α 작음 0.1"] --> A1["한 시계열이 거의 전부"]
    M["α 보통 1~1.5"] --> A2["적당히 섞임"]
    H["α 큼 10"] --> A3["거의 균등 평균"]
```

## 예시
```python
import numpy as np
def tsmixup(series_list, K=3, alpha=1.5, length=256):
    k = np.random.randint(1, K + 1)
    picks = [series_list[i] for i in np.random.choice(len(series_list), k)]
    scaled = [(s[:length] - s[:length].mean()) / (np.abs(s[:length]).mean() + 1e-8) for s in picks]
    lam = np.random.dirichlet(np.ones(k) * alpha)       # 합 = 1
    return sum(l * s for l, s in zip(lam, scaled))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [mixup](#mixup-augmentation) | 두 예시, 가중치 λ ~ Beta(α,α) |
| TSMixup | k개 시계열, 가중치 ~ Dirichlet(α), 스케일링 포함 |
| Beta 분포 | Dirichlet의 2차원 특수한 경우 |
| 볼록 결합 | 가중치 ≥ 0, 합 = 1인 가중 평균 |

## 더 읽을거리
- [Chronos: Learning the Language of Time Series (arXiv 2403.07815)](https://arxiv.org/abs/2403.07815) — TSMixup 정의, Algorithm 1(K=3, α=1.5), 증강 ablation(본문 확인).
