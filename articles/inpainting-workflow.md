# 인페인팅 작업 흐름

> 이미지의 **일부 영역만 지우고 새로 채우는** 작업의 순서. **원본 이미지 + 마스크(흰색=다시 그릴 곳, 검은색=유지) + 프롬프트**를 넣으면 흰 영역만 프롬프트에 맞게 생성된다. 결함 제거, 물체 지우기, 일부 교체에 쓴다.

## 쉽게 말하면
**사진의 일부에 종이를 붙여 가리고 그 부분만 다시 그리는** 일이다. 종이(마스크)가 가리는 곳만 새로 그려지고 나머지는 그대로다. 종이 가장자리를 부드럽게 하면(마스크 블러) 새 그림과 원본의 경계가 덜 티 난다.

## 자세히
(Hugging Face Diffusers *Inpainting* 가이드, 직접 읽음)
- **기본 절차**
  1. 인페인팅 체크포인트를 `AutoPipelineForInpainting`으로 불러온다.
  2. **원본 이미지**와 **마스크 이미지**를 준비한다. 마스크에서 **흰 픽셀 = 채울 영역, 검은 픽셀 = 유지**.
  3. 프롬프트(와 필요하면 부정 프롬프트)와 함께 호출: `pipeline(prompt=…, image=init_image, mask_image=mask_image)`.
- **마스크 만들기**: 직접 마스크를 만들어야 하며 문서는 스케치 도구(Space)를 안내한다. **마스크 블러**(`blur_factor`)를 키우면 마스크 가장자리가 부드러워져 원본과 새 영역의 전환이 매끄럽다. 0에 가까우면 경계가 선명.
- **체크포인트 선택**: 인페인팅 전용(예: Stable Diffusion Inpainting — 512×512로 미세조정된 잠재 확산 모델, SDXL Inpainting, Kandinsky 2.2)은 **전환이 자연스럽지만 마스크 밖도 바뀔 수** 있다. 일반 체크포인트도 가능하나 **마스크 윤곽이 보이는 등 품질이 낮을 수** 있고 마스크 밖은 비교적 보존한다. 물체 제거 같은 단순 작업은 차이가 작다. 마스크 밖을 **반드시 그대로** 두려면 `apply_overlay()`로 덮어쓰되 전환이 덜 자연스러울 수 있다.
- **핵심 매개변수**
  - `strength`: 원본에 더하는 **잡음의 양**. 높으면 원본과 **더 달라지고 품질↑·시간↑**, 낮으면 원본과 비슷하고 빠르지만 품질이 떨어질 수 있다.
  - `guidance_scale`: 프롬프트와의 일치도. 높으면 프롬프트에 엄격, 낮으면 다양.
  - `negative_prompt`: 원하지 않는 것을 피하게 한다.
  - `padding_mask_crop`: 마스크 영역을 여백과 함께 잘라 **확대해 인페인팅한 뒤 원본에 합성**해 품질을 높인다.
- **연결(체인)**: 텍스트→이미지로 만든 뒤 인페인팅으로 일부만 수정, 또는 인페인팅 뒤 이미지→이미지로 마무리. 같은 VAE를 쓰면 `output_type="latent"`로 잠재 공간에 둔 채 이어 효율을 높인다. 인페인팅은 **마스크 영역만 바꾸는** 정밀 도구, 이미지→이미지는 이미지 전체를 바꾸는 넓은 도구다.
- **구도 제어**: ControlNet 인페인트 조건으로 원본 특징을 강하게 유지할 수 있다([제로 컨볼루션](#zero-convolution), [이미지 조건](#image-conditions)).

## 그림으로 보기
```mermaid
flowchart LR
    I["원본 이미지"] --> P["인페인팅 파이프라인"]
    M["마스크<br/>흰=채움 / 검=유지"] --> P
    T["프롬프트"] --> P
    P --> O["흰 영역만 새로 생성된 이미지"]
```
```mermaid
flowchart TD
    S["strength"] --> L["낮음: 원본과 비슷, 빠름"]
    S --> H["높음: 더 달라짐, 품질↑·느림"]
    B["마스크 블러"] --> B1["경계 전환 부드럽게"]
    C["padding_mask_crop"] --> C1["영역을 확대해 작업 후 합성"]
```

## 예시
```python
pipeline = AutoPipelineForInpainting.from_pretrained(
    "stable-diffusion-v1-5/stable-diffusion-inpainting", dtype=torch.float16, variant="fp16")
image = pipeline(prompt="a black cat, highly detailed",
                 negative_prompt="bad anatomy, deformed",
                 image=init_image, mask_image=mask_image,
                 strength=0.8, guidance_scale=7.5).images[0]
```
상품 사진에서 배경의 불필요한 물체를 지울 때 마스크로 물체를 칠하고 프롬프트를 배경 설명("wooden table")으로 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이미지→이미지 | 이미지 전체를 비슷하게 새로 생성. 인페인팅은 마스크 영역만 |
| [ControlNet](#controlnet) | 구조 조건으로 구도 유지. 인페인팅은 영역 교체 |
| 아웃페인팅 | 이미지 바깥으로 확장(해석). 같은 원리의 변형 |

## 더 읽을거리
- [Diffusers: Inpainting](https://huggingface.co/docs/diffusers/using-diffusers/inpaint) — 마스크 규칙·매개변수·체크포인트 선택·체인(직접 읽음).
