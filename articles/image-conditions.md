# 이미지 조건 종류

> ControlNet 같은 도구에서 이미지 생성을 **구조적으로 안내하려고 함께 넣는 "조건 이미지"의 종류**. 대표가 **엣지(윤곽선)·깊이 지도·분할(영역 구분)·사람 자세(포즈)**이며, 텍스트 프롬프트는 "무엇을", 조건 이미지는 "어디에·어떤 형태로"를 정한다.

## 쉽게 말하면
**밑그림 종이**를 화가에게 주는 것과 같다. "고양이를 그려 줘"(프롬프트)만 하면 위치·자세가 제멋대로지만, 윤곽선 스케치(엣지)나 "여기가 앞, 저기가 뒤" 표시(깊이), "이 영역은 하늘, 이 영역은 바닥"(분할), 막대 인형 자세(포즈)를 함께 주면 구도가 그대로 유지된다.

## 자세히
(ControlNet 논문 arXiv 2302.05543 초록, Hugging Face Diffusers *ControlNet* 가이드, 직접 읽음)
- **ControlNet이 하는 일**: 사전학습된 확산 모델(예: Stable Diffusion)에 **엣지·깊이·분할·사람 자세** 같은 공간 조건을 더한다. 원 모델은 **잠그고**(동결) 학습 가능한 **복사본**이 새 조건을 배운다. 단일·다중 조건, 텍스트 프롬프트 유무와 관계없이 쓸 수 있다고 논문은 보고한다.
- **조건 이미지 종류와 만드는 법**
  | 조건 | 의미 | 만드는 법(문서 예) |
  |---|---|---|
  | 엣지(Canny) | 윤곽선 | `cv2.Canny(image, 100, 200)`로 만든 흑백 윤곽 이미지(채널 3개로 복제) |
  | 깊이 | 앞뒤 거리 | DPT 깊이 추정 모델(`Intel/dpt-hybrid-midas`) 출력을 0~1로 정규화 |
  | 분할 | 영역 구분 | 분할 모델로 영역별 색을 칠한 지도(해석) |
  | 포즈 | 사람 관절 | 포즈 추정기로 골격 그림(해석) |
- **사용법**: ControlNet 모델을 불러 파이프라인에 `controlnet=`로 넘기고 `control_image=`에 조건 이미지를 준다. **`controlnet_conditioning_scale`**(예 0.5)이 조건이 생성을 얼마나 강하게 이끄는지 정한다. 여러 조건(예: 엣지+깊이)은 **리스트**로 넘기고 각 스케일을 조정하며, 조건 이미지는 파이프라인 크기에 맞게 **리사이즈**한다. 겹치는 영역은 마스크로 나눈다.
- **게스 모드**: 프롬프트 없이 조건만으로 생성. ControlNet 잔차를 블록 깊이별로(얕은 층 약 0.1 → 중간 1.0) 조정해 얕은 층이 과하게 구속하지 않게 한다.
- **교육 활용(해석)**: 디자이너가 러프 스케치나 3D 블록아웃을 조건으로 주고 스타일만 바꾸는 작업 흐름에 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    O["원본 이미지"] --> E["Canny: 윤곽선"]
    O --> D["깊이 추정: 깊이 지도"]
    O --> P["포즈 추정: 골격"]
    E --> C["ControlNet"]
    D --> C
    P --> C
    T["텍스트 프롬프트"] --> C
    C --> G["구도를 유지한 새 이미지"]
```
```mermaid
flowchart TD
    S["controlnet_conditioning_scale"] --> L["낮음: 느슨하게 참고"]
    S --> H["높음: 조건에 강하게 구속"]
```

## 예시
```python
import cv2, numpy as np
from PIL import Image
img = np.array(original_image)
edges = cv2.Canny(img, 100, 200)[:, :, None]
canny_image = Image.fromarray(np.concatenate([edges]*3, axis=2))
out = pipeline(prompt, control_image=canny_image, controlnet_conditioning_scale=0.5).images[0]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [ControlNet](#controlnet) | 조건을 받아들이는 모델 구조. 이 노드는 넣는 조건의 종류 |
| 텍스트 프롬프트 | 의미·스타일 지시. 조건 이미지는 공간 구조 지시 |
| [LoRA](#lora) | 스타일·대상 학습. 조건 이미지는 생성 때마다 구조 제어 |

## 더 읽을거리
- [ControlNet (arXiv 2302.05543)](https://arxiv.org/abs/2302.05543) — 엣지·깊이·분할·포즈 조건(초록 직접 읽음).
- [Diffusers: ControlNet 가이드](https://huggingface.co/docs/diffusers/using-diffusers/controlnet) — Canny·깊이 예, 스케일, 다중 ControlNet, 게스 모드(직접 읽음).
