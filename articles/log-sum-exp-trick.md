# log-sum-exp 트릭

> log(Σ exp(xᵢ))를 계산할 때 **최댓값을 먼저 빼서** exp가 넘치거나(overflow) 0으로 사라지는(underflow) 것을 막는 방법. softmax와 교차 엔트로피 손실을 안전하게 계산하는 기본 기술이다.

## 쉽게 말하면
아주 큰 숫자 1000, 1001, 1002를 그대로 e의 지수로 올리면 컴퓨터가 감당하지 못한다. 먼저 모두에서 가장 큰 값을 빼서 "가장 큰 것을 0 기준"으로 맞추면 숫자가 작아져 계산이 되고, 나중에 뺀 값을 다시 더하면 같은 답이다.

## 자세히
(Wikipedia LogSumExp 기준 + 직접 계산)
- **정의**: LSE(x) = log(exp(x₁)+⋯+exp(xₙ)). "최댓값 함수의 매끄러운 근사"이며 RealSoftMax·다변수 softplus라고도 한다.
- **범위**: max{xᵢ} ≤ LSE(x) ≤ max{xᵢ} + log n.
- **이동 트릭**: x* = max xᵢ일 때 LSE(x) = x* + log(Σ exp(xᵢ − x*)). 이동 후 가장 큰 지수가 0이라 모든 항이 0과 1 사이로 안전하다.
- **직접 계산**: x = (1000, 1001, 1002)에서 순진하게 log(Σ exp)는 `inf`(오버플로)지만 트릭을 쓰면 **1002.4076**. 범위 [1002, 1003.0986] 안이다. 반대로 x = (−1000, −1001, −1002)는 순진하게 `-inf`(언더플로)인데 트릭은 **−999.5924**를 낸다.
- **softmax와의 관계(문서)**: LSE를 xᵢ로 편미분하면 exp(xᵢ)/Σexp(xⱼ)이므로 **LSE의 기울기가 softmax**다. 안정적 softmax도 같은 이동으로 계산: exp(x−x*)/Σexp(x−x*). 위 입력에서 softmax = (0.0900, 0.2447, 0.6652). 앞서 본 [오버플로·언더플로](#underflow-overflow)의 NaN을 피하는 방법이다.
- **교차 엔트로피**: 로짓에서 직접 손실을 계산하는 함수는 내부적으로 LSE 이동을 쓴다(일반 지식, 프레임워크 구현은 이 글에서 확인하지 않았다).
- **한계**: 이동은 오버플로를 막지만, 값들이 최댓값에 비해 극단적으로 작으면 그 항은 여전히 0으로 사라진다(정당한 결과: 영향이 없는 항).

## 그림으로 보기
```mermaid
flowchart LR
    X["x = 1000, 1001, 1002"] --> A["exp(x) → inf"] --> N["log inf = inf ✗"]
    X --> S["x − max = −2, −1, 0"] --> E["exp → 0.135, 0.368, 1"] --> L["log 합 + max = 1002.41 ✓"]
```

```mermaid
flowchart TD
    G["LSE의 기울기"] --> SM["= softmax"]
```

## 예시
```python
import numpy as np
m = x.max()
lse = m + np.log(np.exp(x - m).sum())
softmax = np.exp(x - m) / np.exp(x - m).sum()
```
- 교육 포인트: 손실이 갑자기 NaN이 되는 흔한 원인과 그 처방. "큰 수는 빼고 계산하고 나중에 더한다."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LSE | log Σ exp, 최댓값의 매끄러운 근사 |
| softmax | LSE의 기울기, 확률로 정규화 |
| max | 불연속 기울기, 정확한 최댓값 |
| 순진한 계산 | exp 먼저 → 오버플로 위험 |

## 더 읽을거리
- [LogSumExp (Wikipedia)](https://en.wikipedia.org/wiki/LogSumExp) — 정의, 범위, 이동 트릭, softmax와의 관계.
