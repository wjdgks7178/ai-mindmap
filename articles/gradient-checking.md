# 그래디언트 체크

> 직접 짠 역전파(해석적 기울기)가 맞는지, 함수를 아주 조금 흔들어 얻은 **수치 기울기**와 비교해 검증하는 디버깅 기법.

## 쉽게 말하면
계산기로 구한 답이 맞는지 의심될 때 어림셈으로 한 번 더 확인하는 것과 같다. 어림셈은 느리고 거칠지만 "공식을 잘못 썼는지"는 잡아 준다. 역전파는 손으로 유도하기 쉽게 틀리고, 틀려도 학습이 어느 정도 되는 것처럼 보여서 이런 검증이 필요하다.

## 자세히
- **수치 기울기**: 파라미터 하나(θᵢ)만 ±ε 흔들어 [중심 차분](#central-vs-forward-difference) (J(θ+εeᵢ) − J(θ−εeᵢ)) / 2ε 로 계산한다. 단측 차분보다 2배 비싸지만 2차 근사라 훨씬 정확하다.
- **ε**: 보통 1e-4 안팎(UFLDL). 너무 작으면(예: 1e-20) [반올림 오차](#floating-point-roundoff-step)가 커진다.
- **비교는 상대 오차로**: |a − n| / max(|a|, |n|) (CS231n). 대략 1e-7 미만이면 좋음, 1e-4~1e-2는 의심, 1e-2 초과면 거의 버그. ReLU처럼 꺾이는 점이 있으면 1e-4도 허용될 수 있다.
- **배정밀도(float64)로 검사**: 단정밀도는 맞는 기울기도 1e-2 오차를 낼 수 있다.
- **함정**: 꺾이는 점(ReLU·max)을 건너뛰면 불일치가 난다 / 드롭아웃·랜덤 증강은 끄거나 시드를 고정 / 정규화 항은 따로 검사 / 초기값뿐 아니라 몇 스텝 학습한 지점에서도 확인.
- **비용**: 파라미터 수만큼 순전파가 필요하므로 전체 학습에 쓰지 않고 작은 모델·무작위로 고른 몇 개 좌표만 검사한다. 디버깅용이다.
- **오늘날**: PyTorch·JAX 같은 [자동 미분](#automatic-differentiation-vs-numerical)은 맞게 구현돼 있으나, 직접 쓴 `autograd.Function`·커스텀 연산을 검증할 때 `torch.autograd.gradcheck`가 같은 원리를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    P["파라미터 θ"] --> A["역전파로 해석적 기울기"]
    P --> N["θᵢ를 ±ε 흔들어<br/>수치 기울기"]
    A --> C{"상대 오차<br/>1e-7 미만?"}
    N --> C
    C -->|"예"| OK["구현 신뢰"]
    C -->|"아니오"| BUG["역전파 버그 점검"]
```

```mermaid
flowchart TD
    E["오차 > 1e-2: 버그 가능성 큼"] --> M["1e-4 ~ 1e-2: 의심"]
    M --> G["1e-7 미만: 좋음"]
```

## 예시
```python
import numpy as np
def num_grad(f, x, eps=1e-5):
    g = np.zeros_like(x)
    for i in range(x.size):
        old = x.flat[i]
        x.flat[i] = old + eps; fp = f(x)
        x.flat[i] = old - eps; fm = f(x)
        x.flat[i] = old
        g.flat[i] = (fp - fm) / (2 * eps)
    return g
# rel = abs(a-n) / np.maximum(abs(a), abs(n))
```
- 교육 포인트: 일부러 역전파에 부호 오류를 넣어 상대 오차가 1e-2 이상으로 튀는 모습을 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 그래디언트 체크 | 수치 기울기로 해석적 기울기를 검증(디버깅용, 느림) |
| [자동 미분](#automatic-differentiation-vs-numerical) | 연쇄 법칙을 기계적으로 적용해 정확한 기울기 생성 |
| [중심 차분](#central-vs-forward-difference) | 그래디언트 체크가 쓰는 근사식 |
| [절단 오차](#truncation-error) | 차분 근사 자체의 오차(ε가 클 때 지배적) |

## 더 읽을거리
- [UFLDL: Debugging Gradient Checking](http://ufldl.stanford.edu/tutorial/supervised/DebuggingGradientChecking/) — 공식, ε, 무작위 좌표 검사.
- [CS231n: Neural Networks Part 3](https://cs231n.github.io/neural-networks-3/) — 상대 오차 기준, 배정밀도, 꺾이는 점 주의.
