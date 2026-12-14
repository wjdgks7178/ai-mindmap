# 특징 추출기 vs 전체 파인튜닝

> 사전학습된 모델을 새 과제에 쓰는 두 방식. **특징 추출기(feature extractor)**는 모델 본체를 얼려 두고 마지막 층만 새로 학습하고, **전체 파인튜닝(finetuning)**은 모델 전체를 작은 학습률로 이어서 학습한다.

## 쉽게 말하면
숙련된 요리사(사전학습 모델)를 새 식당에 데려올 때, ① 요리 실력은 그대로 두고 **새 메뉴 이름표(마지막 층)만 바꾸는** 방법과 ② 새 식당의 취향에 맞게 **요리 습관 전체를 조금씩 다듬는** 방법이 있다. 메뉴가 비슷하고 손님(데이터)이 적을수록 ①이 안전하다.

## 자세히
(PyTorch 공식 "Transfer Learning for Computer Vision Tutorial"을 2026-12-14에 읽었다.)
- **두 방식(튜토리얼)**
  | 방식 | 하는 일 |
  |---|---|
  | 파인튜닝 | ImageNet-1000으로 사전학습한 네트워크로 시작해 **모든 파라미터**를 평소처럼 학습 |
  | 고정 특징 추출기 | 마지막 완전 연결층을 뺀 모든 층을 **얼리고**(freeze) 새 마지막 층만 학습 |
- **얼리는 법(튜토리얼)**: `for param in model.parameters(): param.requires_grad = False`로 본체를 얼린다. 새로 만든 층은 기본 `requires_grad=True`라 새 층만 갱신되며, 옵티마이저에는 `model.fc.parameters()`만 넘긴다. 얼린 층은 역전파 계산을 건너뛸 수 있어 더 빠르다.
- **튜토리얼 예(개미 vs 벌, ResNet-18, 25에폭, 배치 4)**: SGD 학습률 0.001·모멘텀 0.9로 두 방식을 비교하면 **파인튜닝 최고 검증 정확도 약 0.935(약 39초)**, **고정 특징 추출기 약 0.954(약 29초)**였다. 데이터가 매우 작은 과제에서 얼린 방식이 더 좋고 빠를 수 있음을 보이는 한 예다(일반화하려면 다른 데이터에서 확인해야 한다).
- **고르는 기준(해석)**
  - 새 데이터가 **적고** 사전학습 데이터와 **비슷**: 특징 추출기가 안전하다.
  - 새 데이터가 **많거나** 사전학습 데이터와 **다름**: 파인튜닝(필요하면 앞쪽 층은 얼리고 뒤쪽만 푸는 부분 파인튜닝).
  - 파인튜닝은 작은 학습률을 쓰고 [층별 학습률](#layer-wise-learning-rate)을 고려한다.
- **LLM 맥락**: 대형 모델의 파라미터 효율 미세조정([LoRA](#lora))은 "본체는 얼리고 작은 부분만 학습"한다는 점에서 특징 추출기 사고방식의 확장이다.

## 그림으로 보기
```mermaid
flowchart TD
  P["사전학습 모델"] --> A["특징 추출기<br/>본체 동결 + 새 헤드 학습"]
  P --> B["전체 파인튜닝<br/>전 층 학습 (작은 학습률)"]
```
```mermaid
flowchart LR
  D{"새 데이터 양·유사도"} -- "적고 비슷" --> A2["특징 추출기"]
  D -- "많거나 다름" --> B2["파인튜닝"]
```

## 예시
```python
model = torchvision.models.resnet18(weights="IMAGENET1K_V1")
for p in model.parameters():
    p.requires_grad = False
model.fc = torch.nn.Linear(model.fc.in_features, 2)   # 새 헤드만 학습
opt = torch.optim.SGD(model.fc.parameters(), lr=0.001, momentum=0.9)
```
- 업무: 사내 불량품 사진 200장으로 분류기를 만들 때 먼저 특징 추출기 방식으로 기준선을 만든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 특징 추출기 | 본체 고정, 새 헤드만 학습. 빠르고 과적합 적음 |
| 전체 파인튜닝 | 전체 갱신. 표현력 높지만 데이터·시간 더 필요 |
| [전이학습](#transfer-learning) | 상위 개념 |
| [분류 헤드 교체](#replace-classifier-head) | 두 방식 모두에서 하는 첫 단계 |

## 더 읽을거리
- [Transfer Learning for Computer Vision Tutorial (PyTorch)](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — 두 방식 비교 코드와 결과(직접 읽음).
