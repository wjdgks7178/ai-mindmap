# 지수·베타 시그마

> 샘플링 단계마다 잡음 수준(σ)을 어떤 간격으로 배치할지 정하는 규칙 중 Karras 외의 두 가지. **지수(exponential)** 간격은 로그 눈금에서 균등하게, **베타(beta)** 간격은 베타 분포 모양에 따라 중요한 구간에 더 많은 단계를 배정한다.

## 쉽게 말하면
등산로에 쉼터를 세우는 간격을 정하는 일이다. 같은 거리마다(선형), 높이가 두 배가 될 때마다(지수), 또는 경사가 가파른 구간에 더 촘촘히(Karras·베타) 세울 수 있다. 어디에 걸음을 쓰느냐가 결과를 바꾼다.

## 자세히
(Diffusers EulerDiscreteScheduler 문서, Beta Sampling 논문 arXiv 2407.12173 초록 기준)
- **옵션**: Diffusers의 Euler 스케줄러는 `use_karras_sigmas`, `use_exponential_sigmas`, `use_beta_sigmas`를 제공하며 베타 시그마는 "Beta Sampling is All You Need" 논문을 참조하라고 안내한다.
- **지수 간격(일반 정의)**: σ를 로그 눈금에서 균등하게 배치 — 연속한 σ의 비가 일정하다.
- **직접 계산(σ_max=14.6, σ_min=0.03, 8개, 설명용 가정값)**:
  - 선형: 14.60, 12.52, 10.44, 8.36, 6.27, 4.19, 2.11, 0.03
  - 지수: 14.60, 6.03, 2.49, 1.03, 0.43, 0.18, 0.07, 0.03 (연속 비율 약 0.413)
  - Karras(ρ=7): 14.60, 7.91, 4.04, 1.92, 0.84, 0.33, 0.11, 0.03
  선형은 큰 σ에 단계를 몰고, 지수는 작은 σ에 가장 촘촘하며, Karras는 그 중간이다.
- **베타 시그마(논문 초록)**: 균등한 시간 간격은 비효율적이다. 일부 잡음 제거 단계가 이미지 내용을 훨씬 크게 바꾸므로 계산을 그곳에 써야 한다. 푸리에 분석으로 *초기에는 저주파 변화가 크고 후반에는 고주파 조정*이 이뤄진다고 보고했다. 시간 단계를 베타 분포 비슷한 곡선에서 뽑아 **초기와 후기의 중요한 단계를 우선**한다. ADM과 Stable Diffusion에서 균등 샘플링보다 FID·IS가 일관되게 나았고 AutoDiffusion과 비슷한 효율이라고 한다(구체 수치와 베타 매개변수는 초록에 없음).
- **어떤 것을 쓸까(일반 관행, 확인 안 함)**: 모델·샘플러·단계 수마다 다르므로 같은 시드로 단계 수를 고정하고 눈으로 또는 지표(FID 등)로 비교한다. 기본은 모델 권장값에서 시작.
- 기반은 [Euler 샘플러](#euler-sampler), [Karras 시그마](#karras-sigmas), [잡음 스케줄과 SNR](#noise-schedule-snr).

## 그림으로 보기
```mermaid
flowchart LR
    S["σ_max"] --> L["선형: 같은 간격"]
    S --> E["지수: 로그 균등"]
    S --> K["Karras: ρ 지수 보간"]
    S --> B["베타: 초기·후기 집중"]
```

```mermaid
flowchart TD
    Q["단계 수 한정"] --> A["큰 σ 구간: 구조(저주파)"]
    Q --> B2["작은 σ 구간: 세부(고주파)"]
    A --> D["어디에 단계를 더 쓸지 결정"]
    B2 --> D
```

## 예시
```python
import numpy as np
smax, smin, N = 14.6, 0.03, 8
exp_sigmas = np.exp(np.linspace(np.log(smax), np.log(smin), N))
```
- 교육 포인트: 같은 25단계라도 단계를 *어디에 배치하느냐*가 이미지 품질을 바꾼다 — 예산 배분의 문제.

## 헷갈리는 것과 비교
| 간격 | 특징 |
|---|---|
| 선형 | 단순, 큰 σ에 치우침 |
| 지수 | 로그 균등, 작은 σ에 촘촘 |
| Karras | ρ로 조절되는 절충 |
| 베타 | 초기·후기 중요 단계 집중(논문 주장) |

## 더 읽을거리
- [Beta Sampling is All You Need (arXiv 2407.12173)](https://arxiv.org/abs/2407.12173) — 초록: 푸리에 분석, 베타 시간 샘플링.
- [Diffusers: EulerDiscreteScheduler](https://huggingface.co/docs/diffusers/en/api/schedulers/euler) — `use_exponential_sigmas`, `use_beta_sigmas` 옵션.
