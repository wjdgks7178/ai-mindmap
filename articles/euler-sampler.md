# Euler 샘플러

> 확산 모델의 확률 흐름 ODE를 **가장 단순한 1차 방법(오일러 방법)**으로 풀어 잡음에서 이미지를 만드는 샘플러. 한 단계마다 모델을 한 번만 호출하며 빠르고 단순해서 널리 쓰인다.

## 쉽게 말하면
눈을 감고 언덕을 내려갈 때 "지금 서 있는 곳의 경사 방향으로 한 걸음 가기"를 반복하는 것이다. 걸음이 작을수록 정확하지만 오래 걸리고, 걸음이 크면 빨리 가지만 경로를 벗어난다. 어디서 큰 걸음을 딛고 어디서 작게 딛느냐가 시그마 스케줄이다.

## 자세히
(Diffusers EulerDiscreteScheduler 문서, Karras 외 2022 EDM 기준 + 직접 실험)
- **출처와 속도**: Diffusers 문서는 Euler 스케줄러가 Karras 외 EDM 논문의 알고리즘 2이며 k-diffusion 구현에 기반하고 "보통 **20~30 단계**에서 좋은 출력을 낼 수 있는 빠른 스케줄러"라고 설명한다.
- **한 단계의 의미(일반 지식, EDM)**: 현재 잡음 수준 σᵢ에서 모델이 복원 추정 D(x;σᵢ)를 내면 기울기 d = (x − D)/σᵢ이고, 다음 σᵢ₊₁까지 x ← x + (σᵢ₊₁ − σᵢ)·d 로 *한 걸음*이다. 모델 호출은 단계당 1회다. 2차 방법(헌)은 단계당 2회 호출하되 더 정확하다.
- **관련 옵션(문서)**: `use_karras_sigmas`(Karras 간격), `use_exponential_sigmas`, `use_beta_sigmas`(Beta Sampling 논문), `timestep_spacing`(linspace/leading/trailing), `final_sigmas_type`(마지막 σ를 0 또는 sigma_min), `s_churn` 등 확률성 매개변수(기본 0 = 결정론적). `scale_model_input`은 입력을 (σ²+1)^0.5로 나눈다.
- **직접 실험(1차원 가우시안)**: 데이터 N(0, 0.5²)에서 최적 복원기 D(x;σ)=x·0.25/(0.25+σ²)를 쓰고 σ_max=80, σ_min=0.002, ρ=7로 오일러를 적용했다. 최종 표준편차(목표 0.5):

| 단계 수 | Karras 간격 | 균등(선형) 간격 |
|---|---|---|
| 5 | 0.234 | 0.014 |
| 10 | 0.367 | 0.030 |
| 20 | 0.431 | 0.061 |
| 40 | 0.464 | 0.120 |

  단계가 늘수록 목표에 접근하지만 1차 오일러는 *분산을 과소 추정*하며(결정론적 ODE에서 큰 걸음의 오차), **Karras 간격이 균등 간격보다 훨씬 빨리 수렴**한다. 큰 σ 영역에 걸음을 몰아 쓰지 않고 작은 σ에 촘촘히 배치하는 효과다(장난감 결과, 실제 이미지 모델에서의 크기는 다를 수 있다).
- **트레이드오프(일반 지식)**: 단계당 호출이 1회라 비용이 낮지만 같은 품질에 더 많은 단계가 필요하다. 소수 단계 목표는 [증류](#distillation-diffusion)나 [LCM](#lcm-lora)이 다룬다.
- 배경은 [확률 흐름 ODE](#probability-flow-ode)와 [EDM 전처리](#edm-preconditioning)다.

## 그림으로 보기
```mermaid
flowchart LR
    S0["σ_max: 순수 잡음"] -->|"d 계산 → 한 걸음"| S1["σ₁"] --> S2["σ₂"] --> SN["σ=0: 이미지"]
```

```mermaid
flowchart TD
    Q["걸음 간격"] --> K["Karras: 작은 σ에 촘촘"]
    Q --> U["균등: 같은 간격"]
    K --> R["같은 단계 수에서 더 정확(실험)"]
```

## 예시
```python
from diffusers import EulerDiscreteScheduler
pipe.scheduler = EulerDiscreteScheduler.from_config(
    pipe.scheduler.config, use_karras_sigmas=True)
image = pipe(prompt, num_inference_steps=25).images[0]
```
(문서의 옵션명을 쓴 개념 예이며 직접 실행하지 않았다.)
- 교육 포인트: "스텝 수를 25로 둔 이유"를 샘플러의 수치 정확도와 비용의 타협으로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Euler | 1차, 단계당 호출 1회 |
| Heun | 2차, 단계당 2회 호출, 더 정확 |
| 확률적 샘플러(ancestral) | 단계마다 잡음 재주입 |
| 증류 모델 | 학습으로 단계 수 자체를 줄임 |

## 더 읽을거리
- [Diffusers: EulerDiscreteScheduler](https://huggingface.co/docs/diffusers/en/api/schedulers/euler) — 20~30단계, 옵션 목록.
- [Elucidating the Design Space of Diffusion-Based Generative Models (arXiv 2206.00364)](https://arxiv.org/abs/2206.00364) — EDM 샘플링.
