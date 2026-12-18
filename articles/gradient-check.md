# 기울기 검사 (gradcheck)

> **직접 짠 미분(역전파) 코드가 맞는지**, 함수값을 아주 조금 바꿔 구한 **수치 기울기(유한 차분)**와 비교해 확인하는 검사. 두 값이 허용 오차 안에서 같으면 통과다. PyTorch는 `torch.autograd.gradcheck`로 제공하며 **배정밀도(float64)** 입력을 전제로 한다.

## 쉽게 말하면
**계산기로 검산**하는 것과 같다. 복잡한 공식으로 답을 구한 뒤, 느리지만 확실한 방법(값을 조금씩 바꿔 변화량을 직접 재기)으로 같은 답이 나오는지 확인한다. 둘이 다르면 공식(미분 코드) 어딘가에 버그가 있다.

## 자세히
(PyTorch `gradcheck` 문서, 직접 읽음 + 유한 차분 오차를 직접 계산)
- **하는 일**: `requires_grad=True`인 부동소수점·복소수 텐서에 대해 **작은 유한 차분으로 구한 기울기**와 **해석적(autograd) 기울기**를 `allclose()`로 비교한다. 복소 출력은 실수·허수 성분을 따로 검사한다.
- **기본값(PyTorch 2.16 문서)**: `eps=1e-06`(유한 차분 간격), `atol=1e-05`, `rtol=0.001`, `raise_exception=True`(실패 시 예외), `nondet_tol=0.0`(비결정성 허용치).
- **배정밀도 필수**: 기본값은 **double precision 입력에 맞춰져** 있어 `FloatTensor` 같은 낮은 정밀도에서는 **실패할 가능성이 높다**. 단정밀도에서는 반올림 오차가 간격 `1e-6` 수준의 차분을 압도하기 때문이다([부동소수점 반올림 오차](#floating-point-roundoff)).
- **왜 간격 선택이 중요한가 — 직접 계산한 예**: `f(x)=sin(x)`, `x=1`에서 참값 `cos(1)`과의 오차(절댓값).
  | 간격 h | 전방 차분 오차 | 중심 차분 오차 |
  |---|---|---|
  | 1e-1 | 4.3e-2 | 9.0e-4 |
  | 1e-3 | 4.2e-4 | 9.0e-8 |
  | 1e-5 | 4.2e-6 | 1.1e-11 |
  | 1e-8 | 3.0e-9 | 2.6e-9 |
  | 1e-12 | 4.3e-5 | 1.2e-5 |
  | 1e-16 | 0.54 | 1.5e-2 |
  h를 줄이면 처음엔 **근사 오차(절단 오차)**가 줄지만, 너무 작아지면 **반올림 오차**가 커져 다시 나빠진다. **중심 차분**이 같은 h에서 훨씬 정확하다. 그래서 적당한 `eps`(1e-6 정도)와 double이 쓰인다.
- **쓰는 때(해석)**: 새 `autograd.Function`을 직접 만들었을 때, 사용자 정의 CUDA 연산의 backward를 검증할 때. 입력은 **작은 크기**로 해야 한다(입력 원소마다 함수를 여러 번 호출하므로 느림). 통과해도 **그 입력 지점에서만** 확인된 것이다.

## 그림으로 보기
```mermaid
flowchart LR
    F["연산 f + 직접 짠 backward"] --> A["해석적 기울기<br/>autograd"]
    F --> N["수치 기울기<br/>(f(x+h)-f(x-h))/2h"]
    A --> C{"allclose?"}
    N --> C
    C -- 예 --> OK["통과"]
    C -- 아니오 --> BUG["backward 버그 의심"]
```
```mermaid
flowchart TD
    H["간격 h"] --> B["너무 큼: 절단 오차"]
    H --> S["너무 작음: 반올림 오차"]
    H --> G["적당함: 1e-6 부근에서 최소"]
```

## 예시
```python
import torch
from torch.autograd import gradcheck

x = torch.randn(4, 3, dtype=torch.double, requires_grad=True)   # float64 필수
w = torch.randn(3, 2, dtype=torch.double, requires_grad=True)
print(gradcheck(lambda x, w: (x @ w).tanh(), (x, w), eps=1e-6, atol=1e-5))   # True 이면 통과
```
```python
import math
f = math.sin; x = 1.0
h = 1e-5
central = (f(x + h) - f(x - h)) / (2 * h)
print(abs(central - math.cos(x)))   # ≈ 1e-11
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [유한 차분](#finite-difference) | 수치 기울기를 만드는 방법 자체 |
| [자동 미분](#automatic-differentiation) | 정확한 해석적 기울기를 계산하는 방법. gradcheck는 그 구현의 검증 |
| 단위 테스트 | 일반 코드 검증. gradcheck는 미분 코드 전용 검증 |

## 더 읽을거리
- [PyTorch: gradcheck](https://docs.pytorch.org/docs/2.16/generated/torch.autograd.gradcheck.gradcheck.html) — 기본값·double 정밀도 주의·비교 방식(직접 읽음).
