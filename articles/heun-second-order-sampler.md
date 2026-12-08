# 헌(Heun) 2차 샘플러

> 오일러 방법에서 한 걸음 더 나아가, **걸음의 시작점과 도착점의 기울기를 평균해** 더 정확하게 이동하는 2차 ODE 샘플러. 단계당 모델을 2번 호출한다. EDM 논문의 알고리즘 1이다.

## 쉽게 말하면
언덕을 내려갈 때 현재 위치의 경사만 믿고 걸음을 내딛는 대신(오일러), 일단 한 걸음 가 보고 도착점의 경사도 확인한 뒤 두 경사의 평균으로 다시 걸음을 정하는 것이다. 정확하지만 한 걸음에 두 번 확인한다.

## 자세히
(Diffusers HeunDiscreteScheduler 문서, EDM 논문 기준 + 직접 실험)
- **출처**: Diffusers 문서는 Heun 스케줄러가 Karras 외 EDM 논문의 알고리즘 1이며 k-diffusion 라이브러리에서 가져온 것이라 설명한다. `use_karras_sigmas`, `use_exponential_sigmas`, `use_beta_sigmas`, `timestep_spacing` 옵션이 [Euler 샘플러](#euler-sampler)와 같이 제공된다.
- **절차(일반 지식)**: ① 현재 σᵢ에서 기울기 dᵢ 계산 ② 오일러로 임시 이동 x′ ③ 도착점 σᵢ₊₁에서 기울기 dᵢ′ 계산 ④ (dᵢ+dᵢ′)/2로 다시 이동. 마지막 단계(σ=0)는 도착점 평가를 생략해 단계당 호출이 2회에서 1회로 줄어든다.
- **직접 실험(1차원 가우시안 N(0,0.5²), 같은 Karras 간격)**: 최종 표준편차(목표 0.5), 모델 호출 수 포함

| 단계 수 | 오일러 | 호출 | 헌 | 호출 |
|---|---|---|---|---|
| 5 | 0.234 | 5 | 1.256 | 9 |
| 10 | 0.367 | 10 | 0.610 | 19 |
| 20 | 0.431 | 20 | 0.523 | 39 |

  비교의 요점: ① 단계 수가 같을 때 헌은 목표에 훨씬 가깝다(20단계 0.523 vs 0.431). ② 그러나 **호출 수를 맞추면** — 호출 약 20회에서 오일러 20단계(0.431, 오차 0.069)가 헌 10단계(0.610, 오차 0.110)보다 낫고, 호출 약 40회에서는 헌 20단계(0.523, 오차 0.023)가 오일러 40단계(0.464, 오차 0.036)보다 낫다. ③ 단계가 너무 적으면(5단계) 헌은 오히려 크게 *넘친다*(1.256). 이 장난감에서 2차 방법의 이득은 호출 예산이 충분할 때 나타난다.
- **실무 해석(해석)**: "헌이 항상 더 좋다"가 아니라 *호출 예산과 단계 수의 균형*을 봐야 한다. 낮은 예산(예: 15~25 호출)에서는 1차 샘플러가 경쟁력이 있을 수 있다. 실제 이미지 모델에서의 크기는 다르다.
- **관련**: [확률 흐름 ODE](#probability-flow-ode)를 푸는 방법이며 [EDM 전처리](#edm-preconditioning)·[Karras 시그마](#karras-sigmas)와 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    A["σᵢ에서 기울기 d"] --> B["오일러로 임시 이동"] --> C["σᵢ₊₁에서 기울기 d′"] --> D["(d+d′)/2로 다시 이동"]
```

```mermaid
flowchart TD
    E["오일러: 1회 호출/단계, 1차 정확도"] --- H["헌: 2회 호출/단계, 2차 정확도"]
    H --> B2["호출 예산이 충분할 때 이득"]
```

## 예시
```python
from diffusers import HeunDiscreteScheduler
pipe.scheduler = HeunDiscreteScheduler.from_config(pipe.scheduler.config)
image = pipe(prompt, num_inference_steps=20).images[0]  # 약 39회 호출
```
(문서의 클래스명을 쓴 개념 예이며 직접 실행하지 않았다.)
- 교육 포인트: 정확도와 비용의 교환을 "한 번에 두 번 확인"으로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Euler | 1차, 호출 N회 |
| Heun | 2차, 호출 약 2N−1회 |
| DPM-Solver류(일반 지식) | 확산 ODE에 특화된 고차 해법 |
| 증류 | 학습으로 단계 수를 줄임 |

## 더 읽을거리
- [Diffusers: HeunDiscreteScheduler](https://huggingface.co/docs/diffusers/en/api/schedulers/heun) — EDM 알고리즘 1, 옵션.
- [Elucidating the Design Space of Diffusion-Based Generative Models (arXiv 2206.00364)](https://arxiv.org/abs/2206.00364) — 약 35번 평가로 FID 1.79(초록).
