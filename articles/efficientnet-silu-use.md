# SiLU가 쓰이는 모델

> SiLU(= Swish, `x·sigmoid(x)`)는 ReLU보다 부드러운 활성화 함수로, **비전 모델과 LLM의 피드포워드 층** 등에서 쓰인다. 어떤 모델이 어디에 쓰는지는 논문·모델 문서에서 확인해야 한다.

## 쉽게 말하면
ReLU는 "음수는 0, 양수는 그대로"인 꺾인 스위치이고, SiLU는 같은 모양을 매끄럽게 다듬은 스위치다. 음수 쪽에서 아주 조금 음의 값을 통과시키는 것이 특징이다.

## 자세히
- **출처 1(확인)**: Ramachandran·Zoph·Le *Searching for Activation Functions*(arXiv 1710.05941, 초록 열람). 자동 탐색(전수·강화학습)으로 얻은 최상의 함수가 **Swish `f(x)=x·sigmoid(βx)`**이며, "더 깊은 모델에서 ReLU보다 잘 작동하는 경향"을 보고한다. ReLU를 Swish로 바꾸면 ImageNet top-1이 **Mobile NASNet-A +0.9%, Inception-ResNet-v2 +0.6%**(초록의 수치. 페이지 요약 문장은 두 수치를 반대로 적었으나 초록 원문 기준). ReLU와 비슷해 대부분 네트워크에서 쉽게 교체 가능.
- **β=1이면 SiLU**: 값 직접 계산(내 파이썬): `f(−4)=−0.0719, f(−2)=−0.2384, f(−1)=−0.2689, f(0)=0, f(1)=0.7311, f(2)=1.7616, f(4)=3.9281`. 최솟값은 **x≈−1.278에서 약 −0.2785**. 즉 음수 영역에서 완전히 0이 아니라 약간 음의 값을 통과(비단조).
- **출처 2(확인)**: Shazeer *GLU Variants Improve Transformer*(arXiv 2002.05202, 2020-02-12, 초록 열람). GLU는 두 선형 사영의 곱이고 한쪽에 시그모이드를 통과시키는데, 이 시그모이드를 **다른 비선형(또는 선형)**으로 바꾼 변형들을 Transformer 피드포워드 층에서 시험해 **일부가 ReLU·GELU보다 품질이 좋다**고 보고한다. 초록은 Swish/SwiGLU를 명시하지 않으므로 "SwiGLU가 최고"라는 확인은 이 글에서 못 했다.
- **미확인(알려진 사실로만 언급)**: EfficientNet 같은 비전 모델과 최근 여러 LLM의 FFN이 SiLU/Swish 계열을 쓴다고 널리 알려져 있으나, 이 글에서는 해당 모델 논문·구현을 직접 열어 확인하지 않았다. 사용 모델의 설정 파일(`hidden_act` 등)로 직접 확인하라.
- **실무(제안)**: PyTorch의 `nn.SiLU`, 모델 설정에 `silu`/`swish`가 있으면 이 함수다.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력 x"] --> S["sigmoid(x)"]
  X --> M["곱: x · sigmoid(x)"]
  S --> M
  M --> Y["SiLU 출력"]
```
```mermaid
flowchart TD
  R["ReLU: 음수는 0, 꺾임"] --- Sw["SiLU: 매끄러움, 음수에서 약간 음의 값"]
```

## 예시
```python
import torch.nn as nn
act = nn.SiLU()          # x * sigmoid(x)
```
- 교육 활용: ReLU와 SiLU 그래프를 겹쳐 그려 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SiLU(Swish, β=1) | x·sigmoid(x), 매끄럽고 비단조 |
| ReLU | max(0,x), 꺾임 |
| GELU | 비슷한 매끄러운 함수(식이 다름) |
| [Swish·SiLU](#swish-silu) | 함수 자체 설명 |

## 더 읽을거리
- [Searching for Activation Functions](https://arxiv.org/abs/1710.05941) — Swish 발견과 ImageNet 수치.
- [GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202) — FFN 게이트 변형.
