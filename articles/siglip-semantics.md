# SigLIP의 의미 정렬

> **SigLIP**은 CLIP과 비슷한 이미지-텍스트 모델(이미지 인코더와 텍스트 인코더가 따로 있음)이다. CLIP이 배치 안의 모든 쌍을 비교하는 softmax 대조 손실을 쓰는 것과 달리, **쌍마다 독립적인 시그모이드 손실**을 써서 큰 배치로 확장하기 쉽고 작은 배치에서도 성능이 좋다고 소개된다.

## 쉽게 말하면
CLIP은 반 전체 학생의 짝을 한꺼번에 놓고 "누구와 누가 짝인가"를 맞추는 시험이다. SigLIP은 학생 한 쌍씩 "이 둘은 짝이다/아니다"를 따로 채점한다. 반 전체를 한 번에 볼 필요가 없어서 대규모로 돌리기 편하다.

## 자세히
(2026-12-19, Hugging Face Transformers의 SigLIP 문서 첫 부분을 열어 읽고 정리. 논문 본문은 읽지 못함)
- **구조**: CLIP처럼 **이미지 인코더와 텍스트 인코더**가 각각 두 모달리티의 표현을 만든다.
- **손실의 차이**: SigLIP은 이미지-텍스트 **쌍별 시그모이드 손실**을 쓴다. 이 손실은 배치 안의 **모든 쌍 유사도에 대한 전역적 관점이 필요 없어서**, 더 큰 배치로 효율적으로 확장할 수 있고 **작은 배치에서도 더 좋은 성능**을 낸다고 문서가 설명한다.
- **사용(문서)**: `pipeline(task="zero-shot-image-classification", model="google/siglip-base-patch16-224")`로 후보 라벨별 유사도를 얻는다(문서 예시: "a Pallas cat", "a lion", "a Siberian tiger").
- **OpenVLA와의 연결**: OpenVLA는 시각 인코더에 DINOv2와 SigLIP의 특징을 결합한다(논문 초록). SigLIP이 언어와 정렬된 의미 정보를 담당한다는 설명은 일반적 해석이다([DINOv2+SigLIP 인코더](#dinov2-siglip-encoder)).
- **의미 정렬이란**: 이미지와 그것을 설명하는 글이 **같은 벡터 공간에서 가까워지도록** 학습하는 것. 그래서 글로 이미지를 찾거나 분류할 수 있다([CLIP 프롬프트 템플릿](#prompt-template-clip)).

## 그림으로 보기
```mermaid
flowchart LR
    I["이미지"] --> IE["이미지 인코더"] --> V1["벡터"]
    T["글"] --> TE["텍스트 인코더"] --> V2["벡터"]
    V1 --> S["쌍마다 시그모이드: 짝인가?"]
    V2 --> S
```
```mermaid
flowchart TD
    C["CLIP: 배치 전체에서 softmax"] --> G["전역 비교 필요"]
    SG["SigLIP: 쌍별 시그모이드"] --> L["전역 비교 불필요 → 확장 쉬움"]
```

## 예시
```python
from transformers import pipeline
clf = pipeline("zero-shot-image-classification", model="google/siglip-base-patch16-224")
clf(image, candidate_labels=["a cat", "a dog"])
```
(문서 예시를 단순화)
- 교육 포인트: "이미지와 글이 같은 지도 위에서 가까운 점이 되도록 학습한다"는 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SigLIP | 쌍별 시그모이드 손실의 이미지-텍스트 모델 |
| CLIP | 배치 전체의 대조(softmax) 손실 |
| [DINOv2+SigLIP](#dinov2-siglip-encoder) | 로봇 모델이 두 인코더를 결합 |
| [CLIP 프롬프트 템플릿](#prompt-template-clip) | 제로샷 분류에서 문구를 구성하는 법 |

## 더 읽을거리
- [SigLIP (Hugging Face 문서)](https://huggingface.co/docs/transformers/main/en/model_doc/siglip) — 시그모이드 손실과 사용법.
- [SigLIP 논문 (arXiv 2303.15343)](https://huggingface.co/papers/2303.15343) — 문서가 링크한 원 논문(본문은 읽지 못함).
