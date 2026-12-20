# Focal Loss

> 이미 잘 맞히는 쉬운 예제의 손실은 크게 깎고 어려운 예제에 학습을 집중시켜, 배경이 압도적으로 많은 탐지 문제(클래스 불균형)를 풀게 한 손실 함수.

## 쉽게 말하면
시험 공부 때 이미 아는 문제 99개와 모르는 문제 1개가 섞여 있다고 하자. 아는 문제를 계속 풀면 시간만 간다. Focal Loss는 아는 문제의 점수 비중을 확 줄이고 모르는 문제에 시간을 몰아 준다.

## 자세히
(Lin 외, RetinaNet 논문 "Focal Loss for Dense Object Detection", arXiv 1708.02002 기준)
- **문제**: 조밀한 1단계 탐지기는 후보 위치가 매우 많고 대부분이 쉬운 배경이라, 전경·배경의 극단적 불균형이 학습 신호를 압도해 2단계 탐지기보다 정확도가 뒤졌다([1단계 vs 2단계](#one-stage-vs-two-stage-detector)).
- **정의**: 정답 클래스의 예측 확률을 p_t라 할 때 교차 엔트로피 CE = −log(p_t)에 변조 인자 (1−p_t)^γ를 곱한다. **FL(p_t) = −(1−p_t)^γ · log(p_t)**. 실전에서는 **α-균형 변형** FL = −α_t (1−p_t)^γ log(p_t)를 쓴다.
- **γ의 역할**: γ=0이면 CE와 같고 γ가 커질수록 쉬운 예제를 더 많이 깎는다. 논문은 **γ=2**가 가장 좋았고 γ∈[0.5, 5]에서 비교적 견고했으며, γ=2일 때 **α=0.25**가 최적이라고 보고한다(γ를 높이면 α를 약간 낮추는 상호작용).
- **직접 계산한 효과**(γ=2, 내 계산): p_t=0.9면 CE 0.1054 → FL 0.0011로 **약 100배** 작아지고, p_t=0.5면 약 4배, p_t=0.1이면 약 1.2배만 줄어든다. 즉 잘 맞힌 예제는 거의 0, 틀린 예제는 거의 그대로다. 논문도 p_t≈0.9에서 100배, p_t≈0.968에서 1000배, 오분류 예제는 p_t≤0.5에서 최대 4배 감소한다고 적는다.
- **결과**: 이 손실로 학습한 단순 조밀 탐지기 RetinaNet(ResNet-101-FPN 백본)이 COCO test-dev AP 39.1을 보고했고, 이전 1단계의 속도를 유지하며 기존 2단계 정확도를 넘었다고 주장한다.
- 2단계 탐지기는 샘플링(예: 양성:음성 1:3)이 암묵적인 α-균형 역할을 한다는 점도 논문이 언급한다.

## 그림으로 보기
```mermaid
flowchart LR
    P["예측 확률 p_t"] --> M["변조 인자 (1 − p_t)^γ"]
    P --> C["교차 엔트로피 −log p_t"]
    M --> F["FL = α_t · 변조 · CE"]
    C --> F
```
```mermaid
flowchart TD
    E["쉬운 예제 p_t=0.9"] --> E2["손실 약 1/100"]
    H["어려운 예제 p_t=0.1"] --> H2["손실 거의 유지"]
    E2 --> G["학습이 어려운 예제에 집중"]
    H2 --> G
```

## 예시
```python
import torch
import torch.nn.functional as F
def focal_loss(logits, targets, alpha=0.25, gamma=2.0):
    p = torch.sigmoid(logits)
    ce = F.binary_cross_entropy_with_logits(logits, targets, reduction="none")
    p_t = p * targets + (1 - p) * (1 - targets)
    a_t = alpha * targets + (1 - alpha) * (1 - targets)
    return (a_t * (1 - p_t) ** gamma * ce).mean()
```
불량품이 전체의 1%뿐인 검사 이미지 분류에도 같은 아이디어를 쓸 수 있다(적용 효과는 데이터로 검증).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 교차 엔트로피 | 모든 예제에 같은 가중 |
| α-균형 CE | 클래스별로 가중 (쉽고 어려움은 구분 못 함) |
| Focal Loss | 쉬운/어려운 예제를 구분해 가중 |
| [Complement NB의 불균형 대응](#complement-naive-bayes) | 모델 구조로 대응(전혀 다른 방식) |

## 더 읽을거리
- [Focal Loss for Dense Object Detection (arXiv 1708.02002)](https://arxiv.org/abs/1708.02002) — 정의와 γ, α 실험.
