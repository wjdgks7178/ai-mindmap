# Leaky ReLU

> ReLU가 음수 입력을 완전히 0으로 자르는 대신 **음수에도 아주 작은 기울기(약 0.01)** 를 주는 변형. 뉴런이 아예 꺼져 버리는 "죽은 ReLU"를 줄이려는 시도다.

## 쉽게 말하면
수도꼭지를 완전히 잠그지 않고 **아주 약하게 졸졸 흐르게** 두는 것이다. 완전히 잠겨 있으면 막힌 이유를 알 방법이 없지만, 조금이라도 흐르면 신호가 있어 다시 열 수 있다.

## 자세히
(Stanford CS231n "Neural Networks Part 1"을 2026-12-13에 읽었다. PyTorch 문서는 리다이렉트만 열려 기본값을 직접 확인하지 못했다. 수치는 이 지도의 계산이다.)
- **정의**: f(x) = x (x>0), f(x) = α·x (x≤0), α는 작은 상수. CS231n은 음수 입력에 **약 0.01의 작은 양의 기울기**를 준다고 설명한다.
- **계산 예**: α=0.01일 때 f(−5) = −0.05, f(2) = 2. ReLU라면 f(−5)=0이다.
- **왜 쓰나(CS231n)**: ReLU는 죽을 수 있다([죽은 ReLU](#dying-relu)). Leaky ReLU는 음수 영역에도 기울기가 0이 아니므로 **기울기가 계속 흐른다**. 다만 문서는 "결과가 항상 일관되지는 않다"고 한다.
- **변형(CS231n)**
  - **PReLU**: 음수 기울기를 **뉴런마다 학습하는 파라미터**로 둔다. 문서는 과제를 가로지른 이득의 일관성이 "현재로서는 불분명"하다고 한다.
  - **Maxout**: ReLU와 Leaky ReLU를 일반화하며 죽지 않지만 **뉴런당 파라미터가 2배**가 된다.
- **조언(CS231n)**: 기본은 ReLU, 학습률을 조심하고 죽은 비율을 모니터링한다. 걱정되면 Leaky ReLU나 Maxout을 시도한다.
- **현대 선택(해석)**: 트랜스포머 계열은 GELU·SiLU 같은 매끄러운 활성화를 많이 쓰지만, 작은 CNN·GAN 등에서는 Leaky ReLU가 여전히 쓰인다(모델별로 다름). α는 하이퍼파라미터이므로 0.01 외 값(0.1, 0.2)도 시도한다.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력 z"] --> C{"z > 0 ?"}
  C -->|"예"| P["출력 z"]
  C -->|"아니오"| N["출력 0.01·z<br/>작은 기울기"]
```
```mermaid
flowchart TD
  R["ReLU: 음수 기울기 0"] --> L["Leaky ReLU: 음수 기울기 약 0.01"]
  L --> PR["PReLU: 기울기를 학습"]
```

## 예시
```python
import torch.nn as nn
act = nn.LeakyReLU(negative_slope=0.01)
```
- 학습 중 죽은 뉴런 비율이 30%를 넘으면 ReLU를 Leaky ReLU로 바꿔 비교한다.
- 교육 소재: 같은 작은 신경망에서 ReLU와 Leaky ReLU의 손실 곡선·죽은 뉴런 비율을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [ReLU](#relu) | 음수는 완전히 0 |
| [죽은 ReLU](#dying-relu) | 해결하려는 문제 |
| [GELU](#gelu) / [SiLU](#swish-silu) | 매끄러운 곡선으로 음수를 다룸 |
| PReLU | 음수 기울기를 학습 |

## 더 읽을거리
- [CS231n: Neural Networks Part 1](https://cs231n.github.io/neural-networks-1/) — ReLU 단점과 Leaky ReLU·PReLU·Maxout 설명(직접 읽음).
