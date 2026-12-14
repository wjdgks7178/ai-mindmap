# 분류 헤드 교체

> 사전학습된 모델의 **마지막 층(분류 헤드)**을 내 과제의 클래스 수에 맞는 새 층으로 바꿔 끼우는 일. 사전학습 모델은 보통 1000개 클래스(ImageNet)를 내므로, 2개 클래스 문제라면 출력 층을 2개로 바꿔야 한다.

## 쉽게 말하면
계산기의 본체(연산 회로)는 그대로 쓰고, **출력 화면(마지막 층)**만 내가 필요한 항목 수에 맞는 것으로 갈아 끼우는 것이다. 본체는 이미 계산을 잘하니, 새 화면에 무엇을 보여 줄지만 가르치면 된다.

## 자세히
(PyTorch 공식 전이학습 튜토리얼을 2026-12-14에 읽었다.)
- **튜토리얼의 코드**: ResNet-18의 마지막 완전 연결층을 이렇게 바꾼다.
  ```python
  num_ftrs = model.fc.in_features
  model.fc = nn.Linear(num_ftrs, 2)   # 2개 클래스
  ```
  `in_features`는 기존 헤드가 받던 특징 벡터의 크기라서 그대로 이어 붙이고, 출력 수만 내 클래스 수로 바꾼다.
- **헤드의 위치는 모델마다 다르다(해석)**: ResNet은 `model.fc`, 일부 모델은 `classifier`, 트랜스포머 계열은 `head` 등 이름이 다르다. 모델 구조를 출력해 마지막 층을 확인한다.
- **새 층은 학습 가능(튜토리얼)**: 새로 만든 층은 기본 `requires_grad=True`다. 본체를 얼렸다면 새 헤드만 갱신된다([특징 추출기 vs 파인튜닝](#feature-extractor-vs-finetune)).
- **초기화와 학습률(해석)**: 새 헤드는 무작위 초기값이라 학습이 필요하다. 전체 파인튜닝에서는 헤드에 본체보다 큰 학습률을 주는 경우가 흔하다.
- **LLM 맥락**: 언어 모델을 분류에 쓸 때도 마지막 hidden 위에 분류 헤드(선형층)를 붙인다. 생성 모델은 헤드를 바꾸는 대신 프롬프트나 [LoRA](#lora)로 적응시키는 경우가 많다.
- **흔한 실수**: 클래스 수를 잘못 맞춤, 손실 함수와 출력 형태 불일치(이진 vs 다중 클래스), 평가 모드 전환 누락.

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 이미지"] --> B["본체 (사전학습)"] --> H1["기존 헤드: 1000 클래스"]
  B --> H2["새 헤드: 내 클래스 수 (예 2)"]
```
```mermaid
flowchart TD
  A["본체 얼림 or 학습"] --> N["새 헤드 학습"]
  N --> V["검증으로 확인"]
```

## 예시
```python
import torch.nn as nn
model = torchvision.models.resnet18(weights="IMAGENET1K_V1")
model.fc = nn.Linear(model.fc.in_features, 5)  # 5종 꽃 분류
```
- 교육 소재: 같은 사전학습 본체에 헤드만 바꿔 고양이/개, 개미/벌, 5종 꽃 같은 서로 다른 문제를 푸는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 헤드 교체 | 출력 층만 교체 |
| 본체 동결 | 나머지 층의 학습 여부 결정 |
| 프롬프트 튜닝/LoRA | 헤드 교체 없이 소량 파라미터만 학습 |
| [전이학습](#transfer-learning) | 상위 개념 |

## 더 읽을거리
- [Transfer Learning for Computer Vision Tutorial (PyTorch)](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — `model.fc` 교체 코드(직접 읽음).
