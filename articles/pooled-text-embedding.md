# Pooled 텍스트 임베딩

> 프롬프트를 **토큰 단위 벡터 묶음(시퀀스)**과 별도로, **문장 전체를 요약한 벡터 하나(pooled)**로도 뽑아 모델에 조건으로 넣는 방식. Stable Diffusion 3 계열은 이 두 가지를 함께 쓴다.

## 쉽게 말하면
책을 소개할 때 "목차 전체"(시퀀스)와 "한 줄 요약"(pooled)을 함께 건네는 것이다. 요약은 전체 분위기를 알려 주고, 목차는 세부 내용을 짚게 해 준다.

## 자세히
(Hugging Face Diffusers의 Stable Diffusion 3 문서, SD3 논문 arXiv 2403.03206 초록 기준)
- **SD3의 텍스트 인코더 3개**(Diffusers 문서): CLIP ViT-L/14(`text_encoder`), OpenCLIP ViT-bigG/14(`text_encoder_2`), T5-XXL(`text_encoder_3`). 파이프라인 인자에 `prompt`, `prompt_2`, `prompt_3`이 따로 있고 지정하지 않으면 `prompt`가 모두에 쓰인다.
- **두 종류의 임베딩 인자**: `prompt_embeds`(텍스트 임베딩)와 `pooled_prompt_embeds`(pooled 텍스트 임베딩)를 미리 계산해 넘길 수 있다. 문서는 둘 다 "미리 만든 임베딩으로 프롬프트 가중치 조정 같은 텍스트 입력 조작에 쓸 수 있다"고 설명한다.
- **모양**: CLIP류의 토큰 시퀀스는 (토큰 수, 차원) 예컨대 (77, 768)이고 pooled는 (768)의 벡터 하나다(내가 모양만 확인한 장난감 배열; 실제 SD3의 차원은 인코더 조합에 따라 다르다).
- **역할 분담(일반 지식, SD3 논문 본문 미열람)**: 시퀀스 임베딩은 이미지 토큰과 함께 어텐션에 들어가 *세부 내용*을 전달하고, pooled 임베딩은 타임스텝 정보와 합쳐져 *모델 전체를 조절하는 전역 조건 벡터*로 쓰인다. 이 구체적 사용법은 이 글에서 출처로 확인하지 않았다.
- **MMDiT(논문 초록)**: 텍스트와 이미지 토큰에 *서로 다른 가중치*를 두고 둘 사이에 *양방향 정보 흐름*을 허용하는 트랜스포머로 텍스트 이해·타이포그래피·사람 선호도를 개선했다고 보고. 초록은 "MMDiT"라는 이름을 직접 쓰지 않는다.
- **실무 팁(Diffusers 문서)**: SD3는 큰 T5-XXL(4.7B 파라미터) 때문에 24GB 미만 VRAM에서 어렵다. 추론 때 T5를 빼면(`text_encoder_3=None`) 메모리가 크게 줄고 성능은 약간만 떨어지며, T5를 8비트로 양자화하는 방법도 있다. CLIP 인코더는 *77토큰*으로 잘려 긴 프롬프트는 `prompt_3`(T5)에 따로 넣는다. T5의 기본 최대 길이는 256이다.
- 관련: 같은 "문장→벡터" 아이디어는 [CLIP 대조 손실](#contrastive-loss-clip)에서 이미지와 같은 공간으로 학습된다.

## 그림으로 보기
```mermaid
flowchart LR
    P["프롬프트"] --> C1["CLIP-L"] --> S1["토큰 시퀀스"]
    P --> C2["OpenCLIP bigG"] --> S2["토큰 시퀀스 + pooled"]
    P --> T5["T5-XXL"] --> S3["토큰 시퀀스"]
    S1 --> J["MMDiT"]
    S2 --> J
    S3 --> J
    S2 -->|"pooled: 전역 조건"| J
```

```mermaid
flowchart TD
    A["시퀀스 임베딩 (L×d)<br/>세부 내용"] --> M["이미지 토큰과 어텐션"]
    B["pooled 임베딩 (d)<br/>전체 요약"] --> G["전역 조건"]
```

## 예시
```python
# 개념 예(Diffusers 문서 인자명, 직접 실행하지 않음)
image = pipe(prompt_embeds=pe, pooled_prompt_embeds=ppe,
             negative_prompt_embeds=npe, negative_pooled_prompt_embeds=nppe).images[0]
```
- 교육 포인트: "AI 그림에서 긴 프롬프트의 뒷부분이 반영되지 않는 이유" — CLIP이 77토큰에서 자르기 때문. 긴 설명은 T5 쪽에 넣는 방법이 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 시퀀스 임베딩 | 토큰마다 벡터(세부) |
| pooled 임베딩 | 문장 전체 요약 벡터 하나 |
| [CLIP 임베딩](#contrastive-loss-clip) | 이미지-텍스트가 같은 공간에 놓인 벡터 |
| T5 인코더 | 긴 문장 이해에 강한 텍스트 전용 인코더 |

## 더 읽을거리
- [Diffusers: Stable Diffusion 3](https://huggingface.co/docs/diffusers/en/api/pipelines/stable_diffusion/stable_diffusion_3) — 3개 인코더, `pooled_prompt_embeds`, T5 생략·양자화, 77토큰 제한.
- [Scaling Rectified Flow Transformers for High-Resolution Image Synthesis (SD3, arXiv 2403.03206)](https://arxiv.org/abs/2403.03206) — 초록: 텍스트·이미지 별도 가중치 트랜스포머.
