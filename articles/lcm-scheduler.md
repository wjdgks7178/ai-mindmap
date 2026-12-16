# LCM 스케줄러 (LCMScheduler)

> 잠재 일관성 모델(LCM) 계열 가속 모델을 **몇 단계(4~6)만에 이미지로 만들어 주는 샘플링 스케줄러**. LCM-LoRA를 쓸 때 기본 스케줄러를 이것으로 바꿔 끼운다.

## 쉽게 말하면
그림을 25번 덧칠하던 화가가 "요령을 익혀 4번 만에 마무리"하게 됐다면, 덧칠 순서표(스케줄러)도 4번용으로 바꿔야 한다. LCMScheduler가 그 새 순서표다.

## 자세히
(Hugging Face 블로그 "SDXL in 4 steps with LCM-LoRA", arXiv 2311.05556 초록, 2026-12-16 확인.)
- 사용: `pipe.load_lora_weights(<LCM-LoRA id>)`로 LoRA를 올리고 `pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)`로 스케줄러 교체. 블로그는 LCMScheduler를 "잠재 일관성 모델에 쓰는 것"이라 설명한다.
- 설정 권장(블로그): `num_inference_steps=4`(1단계는 대략적 형태만, 4~6단계면 대체로 만족, 8단계는 약간 과포화·"만화 같음"). `guidance_scale=1`이면 가장 빠르지만 negative prompt를 무시한다. negative prompt를 쓰려면 1~2 사이 값(더 크면 안 맞는다고 저자들이 발견).
- LCM-LoRA 배경(arXiv 2311.05556, 2023-11): LCM 증류에서 얻은 LoRA 가중치를 **재사용 가능한 가속 모듈**로 보고, 추가 학습 없이 다른 SD 미세조정 모델·LoRA에 꽂을 수 있다고 저자들이 주장. SD-V1.5, SSD-1B, SDXL에 적용.
- 속도(블로그, 배치 1, 4단계 LCM vs 25단계 표준 SDXL): A100 1.2초 vs 3.8초, 4090 0.7초 vs 3.4초, M1 Max 6.5초 vs 64초 등.

## 그림으로 보기
```mermaid
flowchart LR
  B["SDXL 기본 모델"] --> L["LCM-LoRA 로드"]
  L --> S["스케줄러를 LCMScheduler로 교체"]
  S --> G["4단계·guidance 1 생성"]
  G --> I["이미지"]
```

## 예시
```python
pipe.load_lora_weights("latent-consistency/lcm-lora-sdxl")
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
image = pipe(prompt, num_inference_steps=4, guidance_scale=1).images[0]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LCM-LoRA | 가속용 LoRA 가중치 |
| LCMScheduler | 그 가중치에 맞는 샘플링 순서표 |
| 일반 스케줄러(DDIM 등) | 보통 20~50단계 필요 |

## 더 읽을거리
- [SDXL in 4 steps with LCM LoRA (Hugging Face)](https://huggingface.co/blog/lcm_lora) — 사용법·속도 표.
- [LCM-LoRA (arXiv 2311.05556)](https://arxiv.org/abs/2311.05556) — 범용 가속 모듈 주장.
