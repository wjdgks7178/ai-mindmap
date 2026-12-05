# 파라미터 동결 (Freezing)

> 사전학습된 모델의 일부 층에 `requires_grad=False`를 줘서 **학습에서 제외(고정)**하고, 나머지(보통 마지막 분류층)만 새로 학습하는 기법이다. 전이 학습의 핵심 도구다.

## 쉽게 말하면
숙련된 요리사(사전학습 모델)를 새 식당에 데려올 때, 칼질·불 조절 같은 기본기는 그대로 두고 **이 식당 메뉴 주문서(마지막 층)만** 새로 익히게 하는 것이다. 기본기를 건드리지 않으니 빨리 배우고 적은 재료(데이터)로도 된다.

## 자세히
(출처: PyTorch Transfer Learning 튜토리얼을 열어 확인, 2026-12-05.)
- **두 시나리오**: ① 전체 미세 조정(모든 층 학습) ② 고정된 특징 추출기(마지막 층 외 전부 동결). 튜토리얼은 "합성곱망을 처음부터 훈련하는 사람은 매우 적다"고 말한다.
- **동결 방법**: `for p in model.parameters(): p.requires_grad = False`. `backward()`에서 그 가중치의 기울기가 계산되지 않는다. 새로 만든 모듈은 기본 `requires_grad=True`라 교체한 층은 학습된다.
- **층 교체**: ResNet-18(`IMAGENET1K_V1`)의 1000-way `fc`를 `nn.Linear(fc.in_features, 2)`로 교체(개미/벌 2클래스).
- **옵티마이저**: 전체 미세 조정은 `SGD(model.parameters(), lr=0.001, momentum=0.9)`, 특징 추출기는 `SGD(model.fc.parameters(), ...)`처럼 학습할 층만 넘긴다.
- **튜토리얼의 실행 결과(해당 설정, 소규모 데이터)**: 훈련 이미지 클래스당 약 120장, 25에폭. 전체 미세 조정 검증 정확도 최고 0.9346(약 39초), 특징 추출기 0.9542(약 29초). 데이터가 작을 땐 동결이 더 빠르고 오히려 낫기도 했다(한 번의 실행 결과이며 일반화는 금물).
- **LLM 쪽 연결(일반 지식)**: 큰 모델에서는 전부 동결하는 대신 [LoRA](#lora-finetune) 같은 어댑터만 학습하는 방식이 이 아이디어를 확장한 것이다.

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 이미지"] --> B["사전학습 층들<br/>동결 requires_grad=False"]
  B --> H["새 분류층 fc<br/>학습"]
  H --> O["개미 / 벌"]
```
```mermaid
flowchart TD
  Q{"데이터 양·유사도"} -->|"적고 비슷"| A["특징 추출기: fc만 학습"]
  Q -->|"많거나 다름"| B["전체 미세 조정"]
```

## 예시
```python
import torch.nn as nn, torchvision
m = torchvision.models.resnet18(weights="IMAGENET1K_V1")
for p in m.parameters():
    p.requires_grad = False          # 전부 동결
m.fc = nn.Linear(m.fc.in_features, 2)  # 새 층은 학습 가능
opt = torch.optim.SGD(m.fc.parameters(), lr=0.001, momentum=0.9)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 동결 | 일부 층을 학습에서 제외 |
| 전체 미세 조정 | 모든 층을 낮은 학습률로 계속 학습 |
| [requires_grad](#requires-grad) | 동결을 구현하는 스위치 |
| `no_grad()` | 구역 단위로 기록 중지(추론용) |
| [LoRA](#lora-finetune) | 원본은 동결하고 작은 추가 가중치만 학습 |

## 더 읽을거리
- [PyTorch — Transfer Learning for Computer Vision](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — 동결·층 교체·옵티마이저 예제(열어서 확인).
