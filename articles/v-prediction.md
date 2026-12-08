# v-예측

> 확산 모델이 잡음(ε)이나 깨끗한 원본(x₀) 대신 **속도 v = √ᾱ·ε − √(1−ᾱ)·x₀** 를 예측하도록 학습하는 방식. 잡음이 거의 100%인 마지막 시점에서도 원본을 복원할 수 있어 종단 SNR 0 스케줄과 잘 맞는다.

## 쉽게 말하면
원과 위의 점을 생각하자. 점의 위치는 "원본 쪽 성분"과 "잡음 쪽 성분"의 비율로 정해지고, 그 점이 원 위를 움직이는 *속도*가 v다. 원본이 거의 보이지 않는 구간에서도 속도를 알면 두 성분을 다 되찾을 수 있다.

## 자세히
(Diffusers DDIMScheduler 문서, Lin 외 arXiv 2305.08891, 직접 계산 기준)
- **세 가지 예측 대상**(Diffusers `prediction_type`): `epsilon`(잡음 예측), `sample`(원본 예측), `v_prediction`(Imagen Video 논문 2.4절의 v). `get_velocity`는 "√ᾱ·noise − √(1−ᾱ)·sample"로 계산한다고 문서에 명시돼 있다.
- **정의**: xₜ = √ᾱ·x₀ + √(1−ᾱ)·ε 일 때 v = √ᾱ·ε − √(1−ᾱ)·x₀. 두 식은 x₀ = √ᾱ·xₜ − √(1−ᾱ)·v, ε = √(1−ᾱ)·xₜ + √ᾱ·v 로 서로 복원된다(대수적 사실, 아래 실험으로 확인).
- **직접 확인**: x₀~N(0,0.5²), ε~N(0,1)에 대해 ᾱ=0.9999, 0.5, 0.01, 4e-5, 0.0에서 `x₀ = √ᾱ·xₜ − √(1−ᾱ)·v`가 모두 성립했다. 반면 ε-예측에서 x₀ = (xₜ − √(1−ᾱ)ε)/√ᾱ 는 **ᾱ=0에서 0으로 나누기**라 복원 불가였다. v의 분산은 0.25~1.0 범위로 유지돼 크기가 안정적이다.
- **왜 중요한가(논문·문서)**: 흔한 스케줄은 마지막 시점의 SNR을 0으로 만들지 않아 Stable Diffusion이 *중간 밝기 근처* 이미지에 갇힌다. 제안된 네 가지 수정: 종단 SNR 0으로 스케줄 재조정(`rescale_betas_zero_snr=True`), **`v_prediction`으로 학습**(`--prediction_type="v_prediction"`), 마지막 시점부터 샘플링(`timestep_spacing="trailing"`), CFG 재조정(`guidance_rescale=0.7` 예시). 문서는 이를 *실험적* 기능이라 경고한다.
- **관련 목표 비교(일반 지식)**: ε-예측은 낮은 잡음에서, x₀-예측은 높은 잡음에서 각각 불안정할 수 있고 v는 두 영역을 부드럽게 잇는다. 이 해석은 이 글에서 출처로 확인하지 않았다.
- 배경은 [σ 범위](#sigma-min-max), [역방향 과정](#reverse-diffusion-denoising)의 ε 예측 손실.

## 그림으로 보기
```mermaid
flowchart LR
    X0["x₀: 원본"] --> XT["x_t = √ᾱ·x₀ + √(1−ᾱ)·ε"]
    E["ε: 잡음"] --> XT
    XT --> V["v = √ᾱ·ε − √(1−ᾱ)·x₀"]
```

```mermaid
flowchart TD
    A["ᾱ → 0 (순수 잡음)"] --> B["ε 예측: x₀ 복원에 0으로 나눔"]
    A --> C["v 예측: x₀ = √ᾱ·x_t − √(1−ᾱ)·v 로 복원 가능"]
```

## 예시
```python
v = a*eps - s*x0          # a=√ᾱ, s=√(1-ᾱ)
x0_hat = a*xt - s*v_pred  # v 예측값으로 원본 추정
```
- 교육 포인트: "모델이 무엇을 맞히게 하느냐(목표 정의)"가 같은 구조의 모델 품질을 바꾼다는 예.

## 헷갈리는 것과 비교
| 예측 대상 | 장점 | 약점 |
|---|---|---|
| ε(잡음) | 표준, 간단 | 종단 SNR 0에서 x₀ 복원 불가 |
| x₀(원본) | 직관적 | 낮은 잡음 구간에서 불리(일반 지식) |
| v(속도) | 전 구간에서 복원 가능 | 기존 ε 모델과 호환 안 됨 |

## 더 읽을거리
- [Diffusers: DDIMScheduler](https://huggingface.co/docs/diffusers/en/api/schedulers/ddim) — `prediction_type`, `get_velocity`, 네 가지 수정 설정.
- [Common Diffusion Noise Schedules and Sample Steps are Flawed (arXiv 2305.08891)](https://arxiv.org/abs/2305.08891) — 종단 SNR 0과 v-예측.
