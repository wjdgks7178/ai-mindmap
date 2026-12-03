# Classifier-free guidance (CFG)

> 확산 모델이 **글 프롬프트에 얼마나 충실하게 그릴지**를 조절하는 기법이다. "프롬프트 없이 그린 예측"과 "프롬프트로 그린 예측"의 **차이를 키워 더하는** 방식이며, 그 세기를 `guidance_scale`로 정한다. 별도의 분류기가 필요 없다(Ho & Salimans, 2022).

## 쉽게 말하면
화가에게 "아무거나 그려"와 "고양이를 그려"를 각각 시켜 두 그림을 비교하고, **"고양이다움"의 차이를 더 강조**해서 최종 그림에 반영하는 것이다. 강조를 너무 세게 하면 과장되고 부자연스러워지고, 너무 약하면 프롬프트를 무시한다.

## 자세히
(출처: Classifier-Free Diffusion Guidance 논문 arXiv:2207.12598(초록), Hugging Face Diffusers 문서 "Understanding pipelines, models and schedulers"의 코드를 열어 확인, 2026-12-03. 아래 공식은 Diffusers 예제 코드에서 읽은 것이다.)
- **논문 요지**: 별도의 이미지 분류기를 쓰는 기존 "classifier guidance" 대신, **조건부와 무조건부 확산 모델을 함께 학습**하고 두 **score 추정을 결합**한다. 분류기 가이던스와 비슷하게 **샘플 품질과 다양성을 맞바꾸는** 트레이드오프를 만든다.
- **추론 때 계산(Diffusers 예제)**: 같은 단계에서 UNet을 **두 번(무조건 임베딩=빈 문자열, 조건 임베딩=프롬프트)** 돌려 노이즈 예측 두 개를 얻고
  `noise_pred = noise_pred_uncond + guidance_scale * (noise_pred_text - noise_pred_uncond)`
  로 합친다. 즉 **프롬프트 쪽 방향으로 `guidance_scale`배만큼 더 밀어낸다.** 예제 값은 `guidance_scale = 7.5`. 두 번의 순전파를 피하려고 두 입력을 **배치로 묶어 한 번에** 계산한다.
- **무조건 임베딩**: 빈 프롬프트(`""`)를 같은 방식으로 인코딩한 임베딩.
- **스케일의 영향(일반론)**: `guidance_scale = 1`이면 가이던스 없는 조건부 예측과 같다. 값이 클수록 프롬프트에 충실하고 대비가 강해지지만 다양성이 줄고 색이 과포화되는 등 부작용이 생길 수 있다. 모델·스케줄러마다 적정값이 다르다.
- **비용**: 단계마다 계산이 약 2배 → 이를 줄이려고 [few-step 생성](#few-step-generation)·증류 모델은 가이던스를 모델 안에 녹이기도 한다.
- **연결**: [네거티브 프롬프트](#negative-prompt)는 위 식의 "무조건 임베딩" 자리에 **피하고 싶은 글**을 넣어 그 방향에서 멀어지게 하는 응용이다(일반 지식, 이 글에서 직접 검증하지는 않음).

## 그림으로 보기
```mermaid
flowchart LR
  L["노이즈 latent"] --> U1["UNet + 빈 프롬프트"]
  L --> U2["UNet + 프롬프트"]
  U1 --> D["차이 = 프롬프트 방향"]
  U2 --> D
  D --> C["무조건 + 스케일 × 차이"]
  C --> N["다음 단계 latent"]
```
```mermaid
flowchart TD
  G["guidance_scale"] --> G1["작음: 다양하지만 프롬프트 약함"]
  G --> G2["중간 약 7.5: 균형"]
  G --> G3["큼: 프롬프트 강하나 과포화·다양성 감소"]
```

## 예시
```python
noise_pred_uncond, noise_pred_text = noise_pred.chunk(2)
noise_pred = noise_pred_uncond + guidance_scale * (noise_pred_text - noise_pred_uncond)
```
교육 활동: 같은 시드·프롬프트로 `guidance_scale`을 1, 4, 7.5, 15로 바꿔 생성하고 프롬프트 충실도와 다양성을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Classifier guidance | 별도 분류기의 기울기로 유도 |
| Classifier-free guidance | 조건부·무조건부 예측의 차이로 유도(분류기 불필요) |
| guidance_scale | 차이를 얼마나 증폭할지 정하는 값 |
| [네거티브 프롬프트](#negative-prompt) | 무조건 자리에 피할 글을 넣는 응용 |
| [확산 모델](#diffusion-model) | CFG가 쓰이는 생성 모델 |

## 더 읽을거리
- [Classifier-Free Diffusion Guidance (arXiv:2207.12598)](https://arxiv.org/abs/2207.12598) — 아이디어와 품질-다양성 트레이드오프(초록 열어서 확인).
- [Diffusers — Understanding pipelines, models and schedulers](https://huggingface.co/docs/diffusers/using-diffusers/write_own_pipeline) — guidance_scale=7.5 코드(열어서 확인).
