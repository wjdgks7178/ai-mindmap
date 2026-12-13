# GELU

> **GELU(Gaussian Error Linear Unit)** 는 입력 x에 "표준 정규분포가 x보다 작을 확률 Φ(x)"를 곱한 활성화 함수 **x·Φ(x)** 다. ReLU처럼 0 아래를 자르되 **부드럽게** 곡선으로 처리하며, BERT·GPT 계열 트랜스포머에서 널리 쓰였다.

## 쉽게 말하면
ReLU는 "양수면 통과, 음수면 차단"의 칼같은 문이다. GELU는 입력이 클수록 문이 더 활짝 열리고, 작을수록 거의 닫히는 **부드러운 자동문**이다. 입력의 부호가 아니라 **값의 크기**로 얼마나 통과시킬지 정한다.

## 자세히
(Hendrycks & Gimpel "Gaussian Error Linear Units (GELUs)"(arXiv 1606.08415, 2016-06-27 제출, v5 2023-06-06)와 Ramachandran 외 "Searching for Activation Functions"(arXiv 1710.05941) 초록을 2026-12-13에 읽었다. 표의 숫자는 이 지도에서 직접 계산했다.)
- **정의(논문)**: GELU(x) = **x · Φ(x)**, Φ는 표준 정규분포의 누적분포함수. 논문은 GELU가 ReLU처럼 **부호로 입력을 거르는(gate)** 대신 **값으로 가중**한다고 설명한다.
- **성능 주장(논문)**: ReLU·ELU와 비교해 컴퓨터 비전, 자연어 처리, 음성 과제에서 개선을 보고한다(저자 주장).
- **값 비교(이 지도의 계산)**
  | x | ReLU | GELU | SiLU(Swish, β=1) |
  |---|---|---|---|
  | −3 | 0 | −0.0040 | −0.1423 |
  | −1 | 0 | −0.1587 | −0.2689 |
  | −0.5 | 0 | −0.1543 | −0.1888 |
  | 0 | 0 | 0 | 0 |
  | 0.5 | 0.5 | 0.3457 | 0.3112 |
  | 1 | 1 | 0.8413 | 0.7311 |
  | 3 | 3 | 2.996 | 2.8577 |
  - 큰 양수에서는 ReLU와 거의 같고(3 → 2.996), 0 근처에서 **매끄럽게 휘어** 있다. **작은 음수에서는 약간 음의 값**을 내며(−1 → −0.1587), 아주 큰 음수(−3)에서는 거의 0이다.
- **SiLU/Swish와의 관계**: Swish는 x·sigmoid(βx)로, 자동 탐색으로 발견되었고 ImageNet 정확도를 ReLU 대비 Mobile NASNet-A에서 0.9%p, Inception-ResNet-v2에서 0.6%p 올렸다고 보고된다(논문 초록). GELU와 모양이 비슷하다. 시그모이드로 근사한 GELU 식도 쓰인다(일반 지식).
- **왜 쓰나(해석)**: 미분이 모든 구간에서 매끄럽고(ReLU는 0에서 꺾임) 작은 음수 입력에도 기울기가 살아 있어, 깊은 모델의 학습이 안정적이라고 여겨진다. 트랜스포머의 피드포워드 층에서 GELU가 흔히 쓰였고, 최근 대형 모델은 SwiGLU 같은 게이트형 변형도 많이 쓴다(일반 지식, 모델별로 다름).
- **비용**: ReLU보다 계산이 무겁다(오차 함수 또는 근사 필요). GPU에서는 대개 큰 문제가 아니다.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력 x"] --> P["Φ(x): x보다 작을 확률"]
  X --> M["곱하기"]
  P --> M
  M --> Y["출력 x·Φ(x)"]
```
```mermaid
flowchart TD
  R["ReLU: 0에서 꺾임<br/>음수는 0"] --> C["GELU: 매끄러운 곡선<br/>작은 음수는 약간 음의 값"]
```

## 예시
```python
import torch.nn as nn
act = nn.GELU()          # 트랜스포머 피드포워드 층에 흔히 사용
# 근사 버전: nn.GELU(approximate="tanh")
```
- 교육 소재: ReLU와 GELU를 같은 그래프에 그려 0 근처 차이를 눈으로 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [ReLU](#relu) | max(0, x). 0에서 꺾이고 음수는 완전히 0 |
| [SiLU/Swish](#swish-silu) | x·sigmoid(x). GELU와 비슷한 매끄러운 모양 |
| [Leaky ReLU](#leaky-relu) | 음수에 작은 직선 기울기를 줌 |
| [활성화 함수](#activation-function) | 비선형을 넣는 함수 전반 |

## 더 읽을거리
- [Gaussian Error Linear Units (arXiv 1606.08415)](https://arxiv.org/abs/1606.08415) — GELU 제안(초록 직접 읽음).
- [Searching for Activation Functions (arXiv 1710.05941)](https://arxiv.org/abs/1710.05941) — Swish(초록 직접 읽음).
