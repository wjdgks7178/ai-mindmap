# 활성화 함수 그래프 실습

> ReLU·GELU·SiLU(Swish)의 곡선을 **직접 값으로 계산해 비교**해 보는 실습. 세 함수는 모두 "큰 양수는 거의 그대로 통과, 큰 음수는 거의 0"이라는 큰 모양은 같지만, **0 근처와 음수 구간의 모양**이 달라 학습 성질이 달라진다.

## 쉽게 말하면
수도꼭지 세 종류를 비교하는 것과 같다. ReLU는 **딱 잠기는 밸브**(0 이하에서 물이 완전히 멈춤), GELU와 SiLU는 **부드럽게 조이는 밸브**(0 근처에서 조금씩 줄고, 음수 쪽에서 아주 약간의 역류가 있음)다.

## 자세히
(GELU 논문 arXiv 1606.08415와 Swish 논문 arXiv 1710.05941의 초록을 2026-12-18에 열어 읽고, 값은 파이썬으로 직접 계산)
- **정의**
  - **ReLU**: max(0, x).
  - **GELU**: x·Φ(x), Φ는 표준 정규분포의 누적분포. 논문 초록은 입력을 **부호로 문 열고 닫는(gate)** ReLU와 달리 **값으로 가중**한다고 설명(Hendrycks·Gimpel, 2016-06 제출).
  - **SiLU/Swish**: x·sigmoid(βx). β=1이면 SiLU. Swish는 자동 탐색으로 발견되어 더 깊은 모델에서 ReLU보다 낫다고 보고(Ramachandran 외, 2017-10; ImageNet top-1 Mobile NASNet-A +0.9%, Inception-ResNet-v2 +0.6%).
- **직접 계산한 값**
  | x | ReLU | GELU | SiLU |
  |---|---|---|---|
  | -3 | 0.000 | -0.004 | -0.142 |
  | -2 | 0.000 | -0.046 | -0.238 |
  | -1 | 0.000 | -0.159 | -0.269 |
  | -0.5 | 0.000 | -0.154 | -0.189 |
  | 0 | 0.000 | 0.000 | 0.000 |
  | 0.5 | 0.500 | 0.346 | 0.311 |
  | 1 | 1.000 | 0.841 | 0.731 |
  | 2 | 2.000 | 1.954 | 1.762 |
  | 3 | 3.000 | 2.996 | 2.858 |
- **관찰**: ① 양수가 크면 셋 다 거의 x에 수렴 ② GELU·SiLU는 **음수 영역에서 살짝 음수 값**을 가지며 최솟값이 있다(직접 계산: GELU 최솟값 약 **-0.170**(x≈-0.75), SiLU 약 **-0.278**(x≈-1.28)) ③ x=-2에서 **기울기**(수치 미분): ReLU **0**, GELU 약 **-0.085**, SiLU 약 **-0.091** — ReLU는 음수 쪽에서 기울기가 0이라 학습 신호가 끊긴다([죽은 ReLU](#dying-relu-problem)).
- **연결**: 현대 트랜스포머 계열 FFN은 GELU나 SwiGLU 같은 게이트 변형을 흔히 쓴다([SwiGLU·GLU](#swiglu-glu-variants)).

## 그림으로 보기
```mermaid
flowchart LR
    X["입력 x"] --> R["ReLU: 음수는 0으로 절단"]
    X --> G["GELU: x·Φ(x)"]
    X --> S["SiLU: x·sigmoid(x)"]
```
```mermaid
flowchart TD
    N["음수 구간의 기울기"] --> A["ReLU: 0 → 학습 신호 끊김"]
    N --> B["GELU·SiLU: 작은 음수 기울기 유지"]
```

## 예시
```python
import math
relu = lambda x: max(0, x)
gelu = lambda x: 0.5*x*(1+math.erf(x/math.sqrt(2)))
silu = lambda x: x/(1+math.exp(-x))
for x in (-2, -1, 0, 1, 2): print(x, relu(x), round(gelu(x),3), round(silu(x),3))
```
- matplotlib으로 x를 -4~4로 그리면 세 곡선이 겹쳐 보이며 -2~0 구간의 차이가 눈에 띈다.
- 교육 포인트: 신경망의 "스위치"가 딱딱한 문턱인지 부드러운 문턱인지의 차이를 표 한 장으로.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ReLU | 단순·빠름, 음수 기울기 0 |
| GELU | 가우시안 누적분포로 부드럽게 게이팅 |
| SiLU(β=1)·Swish | sigmoid로 게이팅, 자기 게이트 |
| [ReLU·GELU·Swish 개관](#relu-gelu-swish) | 이 실습의 상위 개념 글 |

## 더 읽을거리
- [Gaussian Error Linear Units (arXiv 1606.08415)](https://arxiv.org/abs/1606.08415) — GELU 정의와 ReLU·ELU 비교를 확인.
- [Searching for Activation Functions (arXiv 1710.05941)](https://arxiv.org/abs/1710.05941) — Swish 정의와 ImageNet 결과를 확인.
