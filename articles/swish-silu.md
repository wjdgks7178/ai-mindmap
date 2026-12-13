# SiLU / Swish

> **x · sigmoid(x)** 형태의 활성화 함수. Google 연구진이 자동 탐색으로 찾아 **Swish**라 불렀고, β=1인 형태를 **SiLU**라고도 한다. ReLU와 비슷하게 생겼지만 **부드럽고, 작은 음수에서 약간 음의 값**을 낸다.

## 쉽게 말하면
ReLU는 "음수면 문을 닫는" 규칙이다. Swish는 입력이 자기 자신에게 "나는 얼마나 통과해도 될까?"를 시그모이드(0~1 점수)로 물어 그 점수만큼만 통과시키는 **스스로 문을 조절하는 방식**(self-gated)이다.

## 자세히
(Ramachandran·Zoph·Le "Searching for Activation Functions"(arXiv 1710.05941, v2 2017-10-27) 초록을 2026-12-13에 읽었다. 값 표는 [GELU](#gelu) 글에서 직접 계산한 것이다.)
- **정의(논문)**: f(x) = **x · sigmoid(βx)**. 논문에서는 β를 상수로 두거나 학습 가능하게 둘 수 있다고 한다. β=1이면 SiLU(Sigmoid Linear Unit)라고 부르는 것이 일반적이다(일반 지식).
- **발견 방식(논문)**: 자동 탐색(전수 탐색과 강화학습 기반 탐색을 결합)으로 새 활성화 함수를 찾아 최고 성능을 낸 것이 Swish다.
- **성능 주장(논문 초록)**: Swish는 **더 깊은 모델에서 ReLU보다 잘 작동하는 경향**이 있고, ImageNet에서 ReLU를 Swish로 바꾸면 Mobile NASNet-A의 top-1 정확도가 **0.9%p**, Inception-ResNet-v2는 **0.6%p** 올랐다고 한다(저자 주장). 구현이 간단해 ReLU 자리에 그대로 바꿔 쓸 수 있다고 한다.
- **모양(이 지도의 계산)**: SiLU(−1) = −0.2689, SiLU(0.5) = 0.3112, SiLU(1) = 0.7311, SiLU(3) = 2.8577. 큰 양수에서는 거의 x, 작은 음수에서는 약간의 음수, 아주 큰 음수에서는 0에 수렴한다. ReLU와 달리 **0에서 꺾이지 않고** 한 번 살짝 내려갔다 올라가는(비단조) 곡선이다.
- **GELU와의 관계**: 모양이 매우 비슷하다. 둘 다 "입력 × 입력이 클수록 커지는 점수" 형태이며, 점수가 정규분포 누적(GELU)이냐 시그모이드(SiLU)냐의 차이다.
- **쓰임(일반 지식)**: EfficientNet 같은 비전 모델, 일부 LLM의 게이트형 FFN(SwiGLU의 "Swish" 부분)에 쓰인다. 모델마다 선택이 다르다.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력 x"] --> S["sigmoid(βx)<br/>0~1 점수"]
  X --> M["곱하기"]
  S --> M
  M --> Y["출력"]
```
```mermaid
flowchart TD
  A["ReLU: 칼같은 문"] --> B["SiLU: 점수만큼 통과"]
  B --> C["GELU: 정규분포 점수로 통과"]
```

## 예시
```python
import torch.nn as nn
act = nn.SiLU()          # x * sigmoid(x), 파이토치에서는 Swish(β=1)와 같음
```
- 교육 소재: ReLU, GELU, SiLU를 같은 입력에서 값 표로 비교하고 "어디서 달라지는가"를 말해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [ReLU](#relu) | 0에서 꺾이고 음수 0 |
| [GELU](#gelu) | 비슷한 모양, 정규분포 점수 사용 |
| [Leaky ReLU](#leaky-relu) | 음수에 고정 기울기. 비단조 아님 |
| [활성화 함수](#activation-function) | 상위 개념 |

## 더 읽을거리
- [Searching for Activation Functions (arXiv 1710.05941)](https://arxiv.org/abs/1710.05941) — Swish 발견과 ImageNet 개선(초록 직접 읽음).
