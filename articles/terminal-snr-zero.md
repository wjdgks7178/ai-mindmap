# 종단 SNR 0

> 확산 학습 스케줄의 **마지막 시점에서 신호 대 잡음비가 정확히 0**이 되도록(원본 신호가 전혀 남지 않도록) 만드는 설계. 흔한 스케줄은 마지막에도 신호가 조금 남아 학습과 추론이 어긋난다.

## 쉽게 말하면
사진을 "완전히 지워진 상태"에서 복원 연습을 해야 하는데 연습 때마다 사진의 희미한 흔적이 남아 있다면, 흔적이 전혀 없는 진짜 시험 상황(순수 잡음에서 시작)에서 헤맨다. 종단 SNR 0은 연습 때부터 "흔적 없는" 상태를 포함시키는 것이다.

## 자세히
(Lin 외, arXiv 2305.08891 초록, Diffusers DDIMScheduler 문서, 직접 계산 기준)
- **문제(논문)**: 흔한 노이즈 스케줄은 마지막 시점이 SNR 0이 되도록 강제하지 않는다. 그런데 추론에서는 모델이 실제로 *순수 가우시안 잡음*을 받아 시작한다. 이 학습-추론 불일치가 Stable Diffusion 출력을 *중간 밝기 근처*에 묶어 매우 밝거나 어두운 이미지를 만들 수 없게 한다.
- **직접 계산(SD1.5류 scaled_linear, T=1000)**: 마지막 ᾱ_T ≈ **0.00466**, 종단 SNR = ᾱ/(1−ᾱ) ≈ **0.0047**, 신호 계수 √ᾱ_T ≈ **0.068**(잡음 계수 0.998). 즉 학습 때 마지막 단계에도 *원본이 약 6.8%의 진폭으로 남아* 있었다. 이 잔여 신호가 평균 밝기 같은 저주파 정보를 흘려 모델이 그 정보를 "미리 알고" 학습하게 만든다(해석).
- **수정 ① 스케줄 재조정**: √ᾱ를 평행이동·확대해 첫 값은 유지하고 마지막 값이 0이 되게 한다. 위 스케줄에서 내가 이 아이디어대로 구현하자 ᾱ_T=0.0, ᾱ₁은 그대로, SNR 범위가 약 1175(첫 단계)→0(마지막)이 됐다(논문 알고리즘을 정확히 재현했다고 단정하지 않는다: 논문 본문은 읽지 않고 서술된 아이디어를 구현했다).
- **함께 필요한 수정(논문·Diffusers)**: ② ε-예측 대신 [v-예측](#v-prediction)으로 학습 — ε-예측은 ᾱ=0에서 x₀ 복원이 0으로 나눗셈이 된다 ③ 항상 마지막 시점에서 샘플링 시작(`timestep_spacing="trailing"`) ④ CFG 재조정(`guidance_rescale=0.7` 예시). Diffusers에서는 `rescale_betas_zero_snr=True` 옵션이고 문서는 *실험적 기능*으로 표시한다.
- **효과**: 더 넓은 밝기 범위의 샘플(매우 밝거나 어두운 장면). 문서는 "offset noise와 느슨하게 관련"이라고 설명한다.
- 범위·시작 σ는 [σ_min·σ_max](#sigma-min-max), SNR 개념은 [노이즈 스케줄과 SNR](#noise-schedule-snr)에서 이어진다.

## 그림으로 보기
```mermaid
flowchart LR
    A["기존 스케줄: 마지막에도 신호 약 6.8% 잔존"] --> B["학습-추론 불일치"] --> C["밝기가 중간으로 쏠림"]
```

```mermaid
flowchart TD
    S["스케줄 재조정: ᾱ_T = 0"] --> V["v-예측으로 학습"]
    V --> T["마지막 시점에서 샘플링 시작"]
    T --> R["CFG 재조정"]
```

## 예시
```python
pipe.scheduler = DDIMScheduler.from_config(
    pipe.scheduler.config,
    rescale_betas_zero_snr=True, timestep_spacing="trailing")
image = pipe(prompt, guidance_rescale=0.7).images[0]
```
(Diffusers 문서의 예를 그대로 옮긴 것이며 직접 실행하지 않았다.)
- 교육 포인트: "AI 그림이 항상 밋밋한 밝기인 이유"를 학습 설계의 작은 결함으로 설명하고, 평가 지표만 보면 놓치는 문제를 눈으로 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 종단 SNR 0 | 마지막 시점에 신호 완전 제거 |
| 오프셋 노이즈 | 밝기 범위를 넓히는 학습 요령(느슨한 관련) |
| 노이즈 스케줄(선형/코사인) | 시점별 잡음 양 설계 |
| CFG 재조정 | 과노출 방지(종단 SNR 0과 함께 제안) |

## 더 읽을거리
- [Common Diffusion Noise Schedules and Sample Steps are Flawed (arXiv 2305.08891)](https://arxiv.org/abs/2305.08891) — 문제 진단과 네 가지 수정(초록).
- [Diffusers: DDIMScheduler](https://huggingface.co/docs/diffusers/en/api/schedulers/ddim) — `rescale_betas_zero_snr`, `trailing`, `guidance_rescale`.
