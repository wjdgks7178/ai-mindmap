# 층 얼리기(freeze)

> 사전학습된 모델의 앞쪽 층 가중치를 **고정(학습 안 함)** 하고 새로 붙인 마지막 층만 학습하는 방법. 데이터가 적을 때 과적합을 줄이고 학습을 빠르게 한다.

## 쉽게 말하면
숙련된 요리사의 칼질과 불 조절은 그대로 두고, 새 식당의 메뉴 레시피만 새로 배우게 하는 것과 같다. 이미 잘하는 기초 기술을 건드리지 않아 빨리, 안정적으로 배운다.

## 자세히
(PyTorch 전이학습 튜토리얼 직접 확인 2026-12)
- **두 가지 시나리오(튜토리얼)**:
  1. **전체 미세조정(finetuning)**: 사전학습 가중치로 시작해 모든 파라미터를 학습.
  2. **고정 특징 추출기(fixed feature extractor)**: 대부분의 층에 `requires_grad = False`로 고정, 마지막 완전연결층을 새 무작위 층으로 교체하고 **그 층만** 학습. 옵티마이저에는 마지막 층의 파라미터만 넘긴다.
- **튜토리얼 설정**: ImageNet의 개미·벌 부분집합(클래스당 학습 약 120장, 검증 75장), SGD 학습률 0.001·모멘텀 0.9, StepLR로 7에폭마다 ×0.1, 25에폭, 배치 4.
- **튜토리얼 결과**: 최고 검증 정확도 — 전체 미세조정 약 **94.8%**(37초), 고정 특징 추출기 약 **96.1%**(28초). 이 작은 데이터에서는 **고정 쪽이 더 정확하고 더 빨랐다**(기울기를 마지막 층에서만 계산하므로).
- **선택 기준(이 지도의 정리)**: 내 데이터가 적고 사전학습 데이터와 비슷하면 고정, 데이터가 충분하거나 도메인이 다르면 일부 층까지 풀어 미세조정([도메인 차이](#domain-shift-vision)). 단계적으로 푸는 방법(gradual unfreezing)도 있다.
- **주의**: 고정한 층의 배치 정규화 통계가 학습 중 갱신되는지(`train()`/`eval()` 모드)를 확인한다. 그렇지 않으면 의도와 다르게 동작할 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 이미지"] --> F["사전학습 층들<br/>고정 requires_grad=False"]
  F --> H["새 마지막 층<br/>학습"]
  H --> O["우리 클래스 출력"]
```

## 예시
```python
for p in model.parameters():
    p.requires_grad = False
model.fc = nn.Linear(model.fc.in_features, 2)      # 새 층만 학습
opt = optim.SGD(model.fc.parameters(), lr=0.001, momentum=0.9)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 층 얼리기 | 일부 층 고정, 나머지만 학습 |
| 전체 미세조정 | 모든 층 학습(작은 학습률) |
| [층별 학습률](#discriminative-learning-rate) | 모두 학습하되 층마다 학습률을 다르게 |
| 처음부터 학습 | 사전학습 없이 무작위 초기화 |

## 더 읽을거리
- [PyTorch: Transfer Learning for Computer Vision Tutorial](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — 두 시나리오·결과(직접 읽음).
