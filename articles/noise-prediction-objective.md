# 잡음 예측 학습 목표

> 확산 모델을 "잡음 낀 이미지 xₜ에서 섞인 잡음 ε을 맞히는 회귀 문제"로 학습하는 방식. 손실은 `‖ε − ε_θ(xₜ, t)‖²` 한 줄(DDPM의 L_simple)이다.

## 쉽게 말하면
오염된 사진 한 장과 "지금 오염 정도"만 주고, 어떤 얼룩이 끼었는지 맞히게 한다. 얼룩을 정확히 짚으면 그것을 빼서 원본에 한 걸음 가까워질 수 있다. 사진을 통째로 복원하라고 시키는 것보다 "얼룩만 맞혀라"가 학습하기 쉽다는 것이 DDPM의 발견이다.

## 자세히
- **학습 한 번**: ① 데이터 x₀ 하나, ② t를 1~T에서 균등 추출, ③ ε~N(0,I), ④ `xₜ = √ᾱₜ·x₀ + √(1−ᾱₜ)·ε`([순방향 과정](#forward-diffusion-process)), ⑤ 손실 `‖ε − ε_θ(xₜ, t)‖²`로 경사 하강. 이것이 Ho et al.(2020) Algorithm 1이다.
- **왜 ε인가**: 역방향의 평균 μ̃ₜ를 직접 맞히는 것(baseline)과 ε을 맞히는 것은 수식상 동치로 바뀐다. 논문 4.2절 주장: μ̃ 예측은 진짜 변분 하한으로 학습할 때만 잘 되고, 가중치 없는 MSE에서는 ε 예측이 훨씬 낫다.
- **L_simple은 가중된 하한**: 진짜 변분 하한(ELBO)의 각 t 항에는 가중치 `β²/(2σ²α(1−ᾱ))`가 붙는다. 직접 계산하면(선형 스케줄, σ²=β) t=1에서 0.5, t=10에서 0.074, t=100에서 0.010, t=500에서 0.006, t=1000에서 0.010이다. 작은 t(잡음이 거의 없는 쉬운 과제)에 가중치가 몰려 있다. L_simple은 이 가중치를 버려 작은 t를 상대적으로 낮추고, 어려운 큰 t에 학습을 집중시킨다. 논문은 이 재가중이 샘플 품질을 높인다고 보고한다.
- **트레이드오프**: 진짜 하한으로 학습하면 코드 길이(NLL)는 더 좋고, L_simple은 샘플 품질(FID)이 더 좋다(논문 4.1절).
- **다른 예측 대상**: x₀ 예측, v 예측(`v = √ᾱ·ε − √(1−ᾱ)·x₀`, Salimans & Ho 2022) 등이 있다. 고해상도·적은 단계 샘플링·SNR 0 끝점에서는 v 예측이 안정적이라고 알려져 있다(주장: 논문 보고, 여기서는 확인하지 않음).
- **스코어 매칭 연결**: ε 예측은 데이터 분포의 스코어 ∇ log p(xₜ)에 `−1/√(1−ᾱₜ)`를 곱한 것과 같다. 그래서 확산 모델과 스코어 기반 모델이 한 틀로 묶인다.

## 그림으로 보기
```mermaid
flowchart LR
    X0["x0 데이터"] --> M["xt 만들기"]
    E["ε 무작위 잡음"] --> M
    T["t 무작위 단계"] --> M
    M --> N["신경망 ε_θ(xt, t)"]
    N --> L["손실: ε 과 예측값의 MSE"]
    E --> L
```

```mermaid
sequenceDiagram
    participant D as 데이터
    participant S as 잡음 주입
    participant N as 모델
    D->>S: x0, t
    S->>N: xt, t
    N-->>S: ε 예측
    S->>N: 정답 ε과 비교해 업데이트
```

## 예시
```python
t = torch.randint(0, T, (B,))
eps = torch.randn_like(x0)
xt = ab[t].sqrt()[:,None,None,None]*x0 + (1-ab[t]).sqrt()[:,None,None,None]*eps
loss = F.mse_loss(model(xt, t), eps)
```
Stable Diffusion 같은 잠재 확산 모델도 같은 손실을 잠재 공간에서 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ε 예측 | 섞인 잡음을 맞힘. DDPM 기본 |
| x₀ 예측 | 깨끗한 원본을 맞힘. 큰 t에서 흐릿한 평균을 내기 쉬움 |
| v 예측 | ε과 x₀의 혼합. SNR 극단에서 안정 |
| [분산 스케줄 β](#variance-schedule-beta) | 잡음 양의 계획. 목표 함수와 별개로 정함 |
| [DDPM](#ddpm) | 이 손실을 정립한 모델 |
| [역방향 과정](#reverse-diffusion-denoising) | 학습된 ε_θ로 실제 생성하는 단계 |

## 더 읽을거리
- [Denoising Diffusion Probabilistic Models (arXiv 2006.11239)](https://arxiv.org/abs/2006.11239) — 3.4절 단순화 목적식과 4.2절 ablation(직접 열어 확인)
- [Lilian Weng: What are Diffusion Models?](https://lilianweng.github.io/posts/2021-07-11-diffusion-models/) — 유도 과정 정리
