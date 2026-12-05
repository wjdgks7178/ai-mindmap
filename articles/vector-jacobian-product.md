# 벡터-야코비안 곱 (VJP)

> 출력이 벡터일 때, 역전파는 **야코비안 행렬 전체를 만들지 않고** 야코비안의 전치에 벡터 v를 곱한 값(Jᵀ·v)만 계산한다. 이것이 autograd 엔진이 하는 일이고, 벡터 출력에 `backward(gradient=...)` 인수가 필요한 이유다.

## 쉽게 말하면
공장에서 부품 100개가 완제품 3개에 영향을 준다고 하자. "부품 100 × 완제품 3" 영향표(야코비안)를 다 만들 수도 있지만, 사장님이 실제로 알고 싶은 건 "완제품 3개를 가중치 v로 합친 총이익"에 부품이 미치는 영향 하나뿐이다. 그 가중치 v를 받아 곧바로 총영향만 거꾸로 계산하는 것이 VJP다. 표 전체를 만드는 것보다 훨씬 싸다.

## 자세히
(출처: PyTorch Autograd 튜토리얼의 "Optional Reading: Vector Calculus"를 열어 확인, 2026-12-05.)
- **야코비안 J**: y = f(x)일 때 ∂yᵢ/∂xⱼ를 모은 행렬. 행 = 출력, 열 = 입력.
- **VJP**: 벡터 v가 스칼라 l = g(y)의 기울기 ∂l/∂y라면, 연쇄 법칙에 의해 **Jᵀ·v = ∂l/∂x**다. 튜토리얼은 "torch.autograd is an engine for computing vector-Jacobian product"라고 설명한다.
- **`backward(gradient=v)`**: 출력 Q가 벡터면 `Q.backward()`만으로는 부족하다. `gradient`가 v(Q와 같은 모양)를 준다. `[1., 1.]`은 l = sum(Q)와 같고, `Q.sum().backward()`와 결과가 같다.
- **예제 수치**: a=[2,3], b=[6,4], Q=3a³−b²=[−12, 65]. 원소별 연산이라 야코비안이 대각 행렬이고, v=[1,1]을 곱하면 `a.grad=9a²=[36, 81]`, `b.grad=−2b=[−12, −8]`.
- **왜 효율적인가(일반 지식)**: 손실은 보통 스칼라이므로 v=1 하나로 모든 파라미터의 기울기를 한 번의 역방향 패스로 얻는다. 이것이 역방향 모드 자동 미분이 신경망에 맞는 이유다.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력 x"] -->|"f"| Y["벡터 출력 y"]
  Y --> L["스칼라 l = g(y)"]
  L -->|"v = ∂l/∂y"| V["Jᵀ·v"]
  V --> GX["∂l/∂x = x.grad"]
```
```mermaid
flowchart TD
  A["출력이 스칼라?"] -->|"예"| B["backward() 그대로"]
  A -->|"아니오"| C["backward(gradient=v) 또는 sum 후 backward"]
```

## 예시
```python
import torch
a = torch.tensor([2., 3.], requires_grad=True)
b = torch.tensor([6., 4.], requires_grad=True)
Q = 3*a**3 - b**2                      # [-12., 65.]
Q.backward(gradient=torch.tensor([1., 1.]))
print(a.grad)   # tensor([36., 81.])
print(b.grad)   # tensor([-12., -8.])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 야코비안 | 모든 편미분 행렬(크고 비쌈) |
| VJP (Jᵀ·v) | v를 곱한 결과만 계산(역방향 모드) |
| [자동 미분](#automatic-differentiation) | VJP를 이어 붙여 기울기를 구함 |
| [계산 그래프](#computational-graph) | VJP를 어느 순서로 적용할지 알려 주는 기록 |

## 더 읽을거리
- [PyTorch — Autograd tutorial](https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) — 야코비안, VJP, gradient 인수 예제(열어서 확인).
