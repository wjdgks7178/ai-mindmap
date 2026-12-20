# Vision Transformer (ViT)

> 이미지를 고정 크기 패치(예: 16×16 픽셀)로 잘라 단어처럼 나열하고, 합성곱 없이 순수 트랜스포머로 분류하는 모델(Google, 2020, "An Image is Worth 16x16 Words").

## 쉽게 말하면
사진을 퍼즐 조각으로 나눈 뒤, 각 조각을 "단어"로 보고 문장 읽듯이 서로 주의(attention)를 주고받으며 사진 전체의 뜻을 파악한다. CNN이 돋보기로 한 구역씩 훑는다면, ViT는 모든 조각이 서로를 한꺼번에 바라본다.

## 자세히
- **출처**: Dosovitskiy 외(arXiv 2010.11929). 초록은 이미지 분류에 CNN이 꼭 필요하지 않으며, 이미지 패치 시퀀스에 순수 트랜스포머를 바로 적용해도 된다고 주장한다. **대규모 데이터로 사전학습**한 뒤 ImageNet, CIFAR-100, VTAB 같은 중소 벤치마크로 전이하면 최신 CNN과 견줄 만한 우수한 결과를 얻고, 학습에 필요한 계산 자원이 비슷한 CNN보다 상당히 적다고 보고한다(구체 수치는 초록에 없음).
- **구조**(Hugging Face 문서): 이미지를 고정 크기 패치로 나눠 토큰 시퀀스로 만든다. 모델 이름 `google/vit-base-patch16-224`는 **base 크기, 패치 16×16, 미세조정 해상도 224×224**를 뜻한다. 224÷16=14이므로 패치는 14×14=196개(내 계산)다. 기본 설정은 은닉 크기 768, 12층, 어텐션 헤드 12, MLP 3072. 분류는 [CLS] 토큰의 최종 은닉 상태에 선형 층을 붙여 한다.
- **실용 메모**(문서): 최상의 결과는 지도 사전학습에서 나오고, 미세조정에서는 224보다 높은 해상도를 쓰는 편이 나을 수 있다. 해상도를 바꿀 때는 사전학습된 위치 임베딩을 보간(`interpolate_pos_encoding=True`)할 수 있다.
- **마스크 이미지 모델링**: 일부 패치를 가리고 복원하는 SimMIM 방식 변형도 제공된다.
- **CNN과의 차이**(해석): CNN은 지역 패턴(국소성)을 구조적으로 내장하지만 ViT는 데이터에서 배워야 해서 데이터가 적으면 불리하고, 대규모 사전학습에서 힘을 낸다는 것이 논문의 요지다.

## 그림으로 보기
```mermaid
flowchart LR
    I["이미지 224×224"] --> P["16×16 패치 196개"]
    P --> E["선형 임베딩 + 위치 임베딩"]
    C["[CLS] 토큰"] --> T
    E --> T["트랜스포머 인코더 12층"]
    T --> H["[CLS] 출력 → 분류 층 → 클래스"]
```
```mermaid
flowchart TD
    A["CNN: 지역 필터를 겹겹이"] --- X["이미지 이해"]
    B["ViT: 패치 전체가 서로 어텐션"] --- X
```

## 예시
```python
from transformers import pipeline
clf = pipeline("image-classification", model="google/vit-base-patch16-224")
print(clf("cat.jpg"))
```
사내 제품 사진 분류 과제에서 [전이학습](#transfer-learning-vision)으로 사전학습 ViT의 마지막 층을 교체해 쓴다. 데이터가 수백 장이면 CNN 백본과 ViT를 둘 다 시험해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ViT | 패치 + 트랜스포머, 대규모 사전학습에 강점 |
| [ResNet](#resnet-residual-learning) | 합성곱 + 잔차 연결, 소규모 데이터에서도 안정 |
| [DETR](#detr-transformer-detector) | CNN 백본 + 트랜스포머 탐지기 (ViT는 분류용 순수 트랜스포머) |
| 텍스트 트랜스포머 | 입력이 단어 토큰, ViT는 이미지 패치 |

## 더 읽을거리
- [An Image is Worth 16x16 Words (arXiv 2010.11929)](https://arxiv.org/abs/2010.11929) — 원 논문 초록.
- [Hugging Face ViT 문서](https://huggingface.co/docs/transformers/model_doc/vit) — 체크포인트·설정·사용법.
