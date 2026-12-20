# DETR (Transformer 탐지기)

> 물체 탐지를 "박스 집합을 한 번에 예측하는 문제"로 바꿔, 앵커와 NMS 없이 Transformer로 끝에서 끝까지 푸는 탐지 모델(Facebook AI, 2020).

## 쉽게 말하면
기존 탐지기는 후보 박스를 수천 개 뿌린 뒤 겹치는 것을 지우는 방식이다. DETR는 "답안 칸 100개"를 미리 주고, 각 칸이 서로 다른 물체 하나를 맡도록 학습시킨다. 맡을 물체가 없으면 "없음"이라고 적는다. 칸이 겹치지 않게 짝을 맞추는 채점 방식이 핵심이다.

## 자세히
- **출처**: Carion 외, "End-to-End Object Detection with Transformers"(arXiv 2005.12872). 초록 기준 COCO에서 Faster R-CNN과 정확도·실행 시간이 대등하다고 보고하고, 앵커 생성과 [NMS](#non-max-suppression)가 필요 없다고 한다.
- **구조**(Hugging Face 문서): ① CNN 백본(논문은 ResNet-50/101)이 특징 맵 `(B, 2048, H/32, W/32)` 생성 → ② 1x1 합성곱으로 d_model=256 투영 후 시퀀스로 펼침 → ③ Transformer 인코더 → ④ 디코더가 **object query**(학습되는 위치 임베딩, 기본 100개)를 병렬 디코딩 → ⑤ 클래스 분류기("no object" 포함)와 박스 MLP.
- **쌍별 매칭 손실**: 100개 예측을 정답과 헝가리안 알고리즘으로 1:1 매칭, 짝 없는 쿼리는 "no object". 손실은 분류 교차엔트로피 + 박스 L1 + generalized IoU. 문서 기본 가중치 class 1, bbox 5, giou 2, 배경 계수 0.1.
- **쿼리 수 의미**: 100은 한 이미지의 최대 탐지 수. COCO 이미지에는 최대 약 70개 물체가 있어 여유를 둔 것이다.
- **확장**: 디코더 출력에 마스크 헤드를 붙이면 panoptic 분할도 가능(`DetrForSegmentation`).
- 학습 팁: 디코더 층마다 보조 손실(`auxiliary_loss`)이 도움 된다고 문서에 적혀 있다. 학습이 느리다는 알려진 약점은 이번에 연 출처에서 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    I["이미지"] --> B["CNN 백본"] --> E["Transformer 인코더"]
    Q["object query 100개"] --> D["Transformer 디코더"]
    E --> D
    D --> H["클래스 + 박스 100개 (병렬)"]
```
```mermaid
flowchart TD
    P["예측 100개"] --> M["헝가리안 매칭: 정답과 1:1"]
    G["정답 물체 N개"] --> M
    M --> L["매칭된 쌍: 분류+박스 손실<br/>나머지: no object"]
```

## 예시
```python
from transformers import pipeline
detector = pipeline("object-detection", model="facebook/detr-resnet-50")
print(detector("http://images.cocodataset.org/val2017/000000039769.jpg"))
```
NMS 임계값을 튜닝할 필요 없이 결과가 바로 나온다. 사무실 사진에서 사람·노트북을 찾는 데모에 쓸 만하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DETR | 집합 예측, NMS·앵커 없음 |
| [1단계 vs 2단계 탐지기](#one-stage-vs-two-stage-detector) | 후보 박스+후처리를 쓰는 전통 계열 |
| [ResNet](#resnet-residual-learning) | DETR가 백본으로 사용 |
| Vision Transformer | 백본 자체를 Transformer로 바꾼 것 |

## 더 읽을거리
- [DETR 논문 (arXiv 2005.12872)](https://arxiv.org/abs/2005.12872) — 초록과 핵심 주장.
- [Hugging Face DETR 문서](https://huggingface.co/docs/transformers/model_doc/detr) — 구조·손실 가중치·사용법.
