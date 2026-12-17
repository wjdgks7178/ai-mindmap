# ReLU·GELU·Swish 계열

> 신경망 층 사이에 넣는 **활성화 함수**들. ReLU는 음수를 0으로 자르는 단순한 함수이고, GELU와 Swish는 **0 근처를 부드럽게** 바꾼 함수로 트랜스포머 계열에서 널리 쓰인다.

## 쉽게 말하면
ReLU는 "음수는 완전히 차단하는 문"이고, GELU·Swish는 "음수도 조금은 통과시키되 작은 입력은 거의 막는 부드러운 문"이다. 문턱이 갑자기 꺾이지 않아 학습 신호가 더 매끄럽게 흐른다.

## 자세히
- **ReLU**: f(x)=max(0, x). 계산이 가장 단순하다. 음수에서 기울기가 0이다.
- **GELU(Hendrycks & Gimpel, arXiv 1606.08415, 2016-06-27 제출·v5 2023-06-06 — 초록 직접 읽음)**: f(x)=x·Φ(x), Φ는 표준 정규분포의 누적분포함수. 논문 표현으로 "ReLU는 입력을 **부호로** 게이트하지만 GELU는 **값으로** 가중"한다. 컴퓨터 비전·자연어·음성 작업에서 ReLU·ELU보다 향상을 보고.
- **Swish(Ramachandran·Zoph·Le, arXiv 1710.05941, 2017-10 — 초록 직접 읽음)**: 자동 탐색(완전 탐색+강화학습)으로 찾은 f(x)=x·sigmoid(βx). 깊은 모델에서 ReLU보다 좋은 경향. 초록은 ReLU를 Swish로 바꾸기만 해도 ImageNet top-1 정확도가 Mobile NASNet-A에서 0.9%p, Inception-ResNet-v2에서 0.6%p 향상됐다고 보고한다. β=1이면 SiLU와 같다(일반 지식).
- **직접 계산한 값(이 지도 작성 시, 파이썬)**
  | x | ReLU | GELU | Swish(β=1) |
  |---|---|---|---|
  | −3 | 0 | −0.004 | −0.142 |
  | −1 | 0 | −0.159 | −0.269 |
  | −0.5 | 0 | −0.154 | −0.189 |
  | 0.5 | 0.5 | 0.346 | 0.311 |
  | 1 | 1 | 0.841 | 0.731 |
  | 3 | 3 | 2.996 | 2.858 |
  GELU·Swish는 작은 음수에서 약간의 음수 출력을 허용하고(−1 근처에서 가장 낮음), 큰 양수에서는 ReLU와 거의 같다.
- **LLM의 FFN에서**: Shazeer, *GLU Variants Improve Transformer*(arXiv 2002.05202, 2020-02-12)는 GLU(두 선형 투영의 성분별 곱, 한쪽에 비선형)의 변형들이 트랜스포머 피드포워드 층에서 ReLU·GELU보다 품질이 좋아질 수 있다고 보고한다(초록 확인, 어떤 변형이 최선인지는 초록에 없음). 이 계열이 SwiGLU 등으로 현대 모델에서 쓰이지만 각 모델의 구체 선택은 이 글에서 확인하지 못했다.
- **선택 요령(해석)**: 작은 CNN·MLP는 ReLU로 충분하고, 트랜스포머를 직접 구현하면 기본 템플릿(GELU 또는 GLU 계열)을 따른다. 성능 차이는 모델·데이터마다 달라 평가로 확인.

## 그림으로 보기
```mermaid
flowchart LR
    X["입력 x"] --> R["ReLU: max(0,x)"]
    X --> G["GELU: x·Φ(x)"]
    X --> S["Swish: x·sigmoid(βx)"]
```
```mermaid
flowchart TD
    N["음수 영역"] --> R1["ReLU: 0으로 차단"]
    N --> G1["GELU·Swish: 약간 통과, 부드러운 곡선"]
```

## 예시
```python
import math
relu=lambda x:max(0,x)
gelu=lambda x:0.5*x*(1+math.erf(x/math.sqrt(2)))
swish=lambda x,b=1:x/(1+math.exp(-b*x))
```
- 교육 포인트: 그래프를 직접 그려 "부드럽게 꺾인다"를 눈으로 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ReLU | 부호로 차단, 단순·빠름 |
| GELU | 정규분포 누적분포로 가중 |
| Swish/SiLU | 시그모이드로 가중 |
| GLU 계열 | 두 투영의 곱(게이트) 구조 |

## 더 읽을거리
- [GELU (arXiv 1606.08415)](https://arxiv.org/abs/1606.08415) — 정의와 비교(초록 직접 읽음).
- [Searching for Activation Functions (arXiv 1710.05941)](https://arxiv.org/abs/1710.05941) — Swish(초록 직접 읽음).
- [GLU Variants Improve Transformer (arXiv 2002.05202)](https://arxiv.org/abs/2002.05202) — FFN용 GLU 변형(초록 직접 읽음).
