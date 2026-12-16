# 스타일 LoRA와 가속 LoRA 조합

> 그림체를 바꾸는 **스타일 LoRA**와 속도를 높이는 **LCM-LoRA**를 한 파이프라인에 **동시에 올려 가중치로 섞어 쓰는** 방법.

## 쉽게 말하면
카메라(기본 모델)에 필터 두 개를 겹쳐 끼운다. 하나는 빠르게 찍히게 하는 필터, 다른 하나는 수채화 느낌 필터다. 각 필터의 진하기(가중치)를 조절해 균형을 맞춘다.

## 자세히
(Hugging Face LCM-LoRA 블로그, 2026-12-16 확인.)
- 각 LoRA를 이름(adapter_name)을 붙여 올리고 `set_adapters`로 가중치를 준다.
```python
pipe.load_lora_weights(lcm_lora_id)
pipe.load_lora_weights("CiroN2022/toy-face", weight_name="toy_face_sdxl.safetensors", adapter_name="toy")
pipe.set_adapters(["lora", "toy"], adapter_weights=[1.0, 0.8])
```
- 블로그 예시는 이어서 4단계, `guidance_scale=0.5`, negative prompt를 사용한다.
- 가중치 감각(일반적 조언, 위 블로그에서 확인한 값은 1.0/0.8뿐): 가속 LoRA는 1.0 근처, 스타일 LoRA는 낮춰 가며 결과를 눈으로 확인한다.
- LCM-LoRA는 다른 미세조정 SD 모델·LoRA에 추가 학습 없이 꽂을 수 있다는 것이 저자들의 주장(arXiv 2311.05556).

## 그림으로 보기
```mermaid
flowchart LR
  B["SDXL"] --> A["LCM-LoRA 가중치 1.0"]
  B --> S["스타일 LoRA 가중치 0.8"]
  A --> M["set_adapters로 합성"]
  S --> M
  M --> G["4단계 생성"]
```

## 예시
- 장난감 얼굴 스타일 LoRA와 LCM-LoRA를 합쳐 4단계 만에 스타일 이미지를 생성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스타일 LoRA | 그림체·캐릭터 변경 |
| 가속 LoRA | 단계 수 감소 |
| 모델 병합 | 가중치를 영구히 섞음(LoRA는 켜고 끌 수 있음) |

## 더 읽을거리
- [SDXL in 4 steps with LCM LoRA](https://huggingface.co/blog/lcm_lora) — 두 LoRA 조합 예제.
