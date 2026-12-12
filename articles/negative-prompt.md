# 네거티브 프롬프트

> 네거티브 프롬프트는 이미지 생성 모델에 **"이런 것은 넣지 마"**라고 알려 주는 입력이다. 화질을 높이려고 "흐릿함, 기형" 같은 단어를 넣거나, 특정 요소를 빼려고 쓴다. 모델에 따라 지원 여부와 효과가 다르다.

## 쉽게 말하면
화가에게 "고양이를 그려 줘(프롬프트). 단, 흐릿하게 그리지 말고 손가락은 다섯 개로(네거티브)"라고 덧붙이는 것이다. 원하는 것을 말하는 것과 별개로 **피하고 싶은 것**을 따로 적는 칸이다.

## 자세히
Hugging Face diffusers 문서(Image-to-image, 열어 확인):
- **정의**: "네거티브 프롬프트는 모델이 이미지에 어떤 것을 **포함하지 않도록** 조건을 건다." 화질 개선(예: "poor details", "blurry")이나 이미지 수정(제외할 대상 지정)에 쓴다.
- **예**: `negative_prompt = "ugly, deformed, disfigured, poor details, bad anatomy"`를 `pipeline(prompt, negative_prompt=..., image=...)`에 넘긴다. 문서는 "jungle"을 네거티브로 넣어 배경에서 정글을 빼는 비교 예시도 보여 준다.
- **한계**: 문서는 네거티브 프롬프트로 부분적으로만 제어할 수 있고, 더 견고한 방법으로 **프롬프트 가중치**(Compel 라이브러리)와 **ControlNet**을 든다([ControlNet](#controlnet)).
- **원리(일반 지식)**: classifier-free guidance(Ho·Salimans, arXiv:2207.12598)는 조건부 모델과 무조건부 모델을 함께 학습해 샘플링 때 두 예측을 조합한다. 많은 구현은 무조건부 자리에 네거티브 프롬프트를 넣어 "그쪽에서 멀어지는 방향"으로 밀어낸다. 그래서 모델·구현마다 지원이 다르다.
- **실무 요령**: ① 한 번에 단어를 너무 많이 넣지 않기 ② 문장보다 짧은 키워드 나열이 흔함 ③ 모델별 가이드 확인(어떤 서비스는 네거티브 입력란이 없고 본문에 "~없이"라고 쓴다) ④ 같은 시드로 네거티브 유무만 바꿔 비교.
- `guidance_scale`을 높이면 프롬프트에 더 충실해진다(문서). 네거티브의 효과도 함께 커질 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  P["프롬프트: 우주비행사, 정글"] --> G["가이던스: 가까워짐"]
  N["네거티브: 흐릿함, 기형"] --> G2["가이던스: 멀어짐"]
  G --> I["이미지"]
  G2 --> I
```
```mermaid
flowchart TD
  C["더 정밀한 제어"] --> W["프롬프트 가중치 (Compel)"]
  C --> CN["ControlNet 조건 이미지"]
  C --> NP["네거티브 프롬프트 (부분 제어)"]
```

## 예시
```python
image = pipe(
    prompt="Astronaut in a jungle, cold color palette, detailed, 8k",
    negative_prompt="ugly, deformed, disfigured, poor details, bad anatomy",
).images[0]
```
- 마케팅 이미지: 배경에서 글자·워터마크가 생기면 네거티브에 "text, watermark"를 넣어 재생성(모델에 따라 효과 다름).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 네거티브 프롬프트 | 제외할 요소를 텍스트로 지정(부분 제어) |
| [ControlNet](#controlnet) | 구조 조건 이미지로 정밀 제어 |
| 프롬프트 가중치 | 개념별 강조 정도 조절 |
| [이미지 프롬프트](#image-prompting) | 원하는 것을 쓰는 방법 전반 |

## 더 읽을거리
- [Image-to-image — Hugging Face diffusers](https://huggingface.co/docs/diffusers/main/en/using-diffusers/img2img) — negative_prompt, guidance_scale, strength(열어 확인)
- [Classifier-Free Diffusion Guidance — arXiv:2207.12598](https://arxiv.org/abs/2207.12598) — 조건·무조건 결합(초록 확인)
