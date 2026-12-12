# 스케줄러 타임스텝

> 확산 파이프라인의 스케줄러는 **디노이징 루프의 각 단계에서 노이즈를 얼마나 걷어 낼지(타임스텝·시그마 배치)를 정하는 구성 요소**다. 스케줄러와 타임스텝 설정에 따라 같은 모델로도 속도와 품질이 달라진다.

## 쉽게 말하면
그림을 지우개로 닦아 낼 때 **어느 구간에서 얼마나 세게 닦을지** 정한 작업 계획표다. 처음엔 크게, 마지막엔 섬세하게 닦는 식으로 계획을 바꾸면 같은 시간에도 결과가 달라진다.

## 자세히
(Hugging Face Diffusers "Schedulers" 문서 직접 읽음, 2026-12-12. 라이브러리 v0.43 문서 기준이며 변동 가능.)
- **역할**: 스케줄러는 **디노이징 루프가 각 스텝에서 얼마나 노이즈를 제거할지** 알려 준다. 스케줄러마다 속도-품질 교환이 다르며, **체크포인트 기본값에서 시작**하고 필요할 때만 바꾸라고 권한다.
- **선택 지침(문서)**: DPM++ 2M SDE Karras는 많은 잠재 확산 체크포인트에 좋은 범용 선택, 증류 모델엔 TCDScheduler, FlowMatch 모델(Qwen-Image, Flux 등)엔 FlowMatchEuler 계열, 애니풍은 Euler 계열, 소수 단계는 LCM 스케줄러(LCM UNet/LoRA 필요, [LCM](#latent-consistency-model)).
- **교체**: 스케줄러는 **설정만 있고 가중치는 없다**. `DPMSolverMultistepScheduler.from_config(pipeline.scheduler.config)`로 기존 설정과 정렬하며 바꾼다. FlowMatch 체크포인트는 호환되는 경우가 아니면 기본 스케줄러 유지.
- **타임스텝 스케줄**: 노이즈 수준을 단계에 어떻게 배분할지. 선형 또는 중요한 구간에 촘촘히(예: **Align Your Steps(AYS)** 는 SDXL에서 **10단계**로 고품질: `[999, 845, 730, 587, 443, 310, 193, 116, 53, 13]`).
- **타임스텝 간격(spacing)**: `leading`, `linspace`, `trailing`. 문서는 **`trailing`이 적은 단계에서 더 세부가 좋다**고 한다(표준 단계 수에서는 차이가 덜 뚜렷).
- **시그마**: 각 단계의 노이즈 크기. **Karras sigmas**는 구조 복원이 중요한 **중간 구간에 시그마를 촘촘히** 배치해 세부가 늘 수 있고, Karras 시그마로 학습된 모델에만 쓸 것을 권한다.
- 단계 수 조절은 [단계-품질 교환](#sampler-step-quality-tradeoff), 해법기 자체는 [확산용 ODE 해법기](#ode-solvers-for-diffusion).

## 그림으로 보기
```mermaid
flowchart LR
  N["노이즈 σ 큼"] --> S1["단계1"] --> S2["단계2"] --> S3["…"] --> C["깨끗한 샘플 σ≈0"]
  SC["스케줄러: 단계별 σ·타임스텝 결정"] -.-> S1
```
```mermaid
flowchart TD
  L["선형 배분: 균등"] -.대비.-> A["AYS·Karras: 중요한 구간에 촘촘히"]
```

## 예시
```python
from diffusers import DPMSolverMultistepScheduler
pipe.scheduler = DPMSolverMultistepScheduler.from_config(
    pipe.scheduler.config, timestep_spacing="trailing")
image = pipe(prompt, num_inference_steps=5).images[0]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스케줄러 | 단계별 노이즈 제거 계획(+해법 알고리즘) |
| 모델(UNet/DiT) | 노이즈를 예측하는 신경망 |
| 타임스텝 스케줄 | 어떤 노이즈 수준을 방문할지 |
| 샘플링 단계 수 | 방문하는 타임스텝의 개수 |

## 더 읽을거리
- [Schedulers — Hugging Face Diffusers](https://huggingface.co/docs/diffusers/using-diffusers/schedulers) — 스케줄러 교체·AYS·spacing·Karras, 직접 읽음.
