# 가우시안 프로세스 커널

> 가우시안 프로세스(GP)에서 **함수가 어떤 모양을 가질지**(추세·부드러움·주기)를 정하는 규칙. 커널을 고르고 조합해 서로 다른 성격의 시계열을 만들 수 있다.

## 쉽게 말하면
GP는 "그럴듯한 곡선들의 주머니"이고, 커널은 그 주머니에 어떤 곡선을 넣을지 정하는 설계도다. 선형 커널은 직선 추세, RBF 커널은 완만한 굴곡, 주기 커널은 반복되는 물결을 만든다.

## 자세히
(Chronos 논문 KernelSynth 설명 기준, arXiv 2403.07815)
- **기본 커널 은행**: 선형(추세), RBF(부드러운 국소 변동), 주기(계절성).
- **조합**: 은행에서 여러 커널을 뽑아 **덧셈(+)·곱셈(×)** 으로 합친다. 예: 선형 + 주기 = 추세가 있는 계절 곡선, 주기 × RBF = 점점 변하는 계절성.
- **샘플링**: 합성한 커널을 가진 **평균 0 GP 사전분포**에서 시계열을 하나 뽑는다.
- 커널을 바꾸면 같은 GP 틀에서 다양한 시계열 족이 나온다(해석).
- 이렇게 만든 합성 데이터를 사전학습에 쓰는 방법은 [합성 데이터로 사전학습](#kernelsynth-synthetic-data).

## 그림으로 보기
```mermaid
flowchart LR
    K1["선형"] --> C["커널 조합 (+, ×)"]
    K2["RBF"] --> C
    K3["주기"] --> C
    C --> G["평균 0 GP"] --> S["시계열 샘플"]
```
```mermaid
flowchart TD
    A["선형 + 주기"] --> A1["추세 있는 계절"]
    B["주기 × RBF"] --> B1["변하는 계절 진폭"]
```

## 예시
```python
from sklearn.gaussian_process.kernels import RBF, ExpSineSquared, DotProduct
k = DotProduct() + ExpSineSquared(length_scale=1, periodicity=24)
x = np.arange(200)[:, None]
y = np.random.multivariate_normal(np.zeros(200), k(x) + 1e-6*np.eye(200))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GP 커널 | 함수 모양의 규칙 |
| 신경망 | 데이터에서 모양 학습 |
| [TSMixup](#tsmixup) | 실제 시계열을 섞는 증강 |

## 더 읽을거리
- [Chronos (arXiv 2403.07815, HTML)](https://arxiv.org/html/2403.07815) — KernelSynth.
