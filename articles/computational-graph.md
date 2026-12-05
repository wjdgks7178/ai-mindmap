# 계산 그래프

> 순전파에서 일어난 **연산을 점(노드)과 화살표로 기록한 방향성 비순환 그래프(DAG)**다. 역전파는 이 기록을 거꾸로 따라가며 기울기를 계산한다. (PyTorch autograd 기준)

## 쉽게 말하면
요리하며 "양파 썰기 → 볶기 → 간하기"를 영수증처럼 적어 두는 것과 같다. 맛이 별로면 영수증을 맨 끝에서부터 되짚어 어느 단계가 맛에 얼마나 영향을 줬는지 따진다. 기록이 없으면 되짚을 길이 없다. 계산 그래프는 그 영수증이고, 코드가 연산할 때마다 자동으로 적는다.

## 자세히
(출처: PyTorch 2.15 Autograd mechanics 문서를 열어 확인, 2026-12-05.)
- **구조**: 잎(leaf)은 입력 텐서, 뿌리(root)는 출력. 역전파는 뿌리에서 잎으로 연쇄 법칙을 적용한다.
- **Function 노드**: 그래프는 내부적으로 `Function` 객체로 이뤄진다. 순전파가 계산하면서 동시에 역방향 그래프를 만든다.
- **`grad_fn`**: 모든 텐서의 `.grad_fn`이 그래프 진입점이다. 사용자가 직접 만들어 `grad_fn`이 없는 텐서가 잎이다.
- **잎과 비잎**: `requires_grad`는 사실상 잎(예: 모델 파라미터)에 의미가 있다. 비잎 텐서는 자동으로 `requires_grad=True`가 된다. `.backward()`가 끝나면 `requires_grad=True`인 잎의 `.grad`에만 기울기가 쌓인다.
- **저장 텐서(saved tensors)**: 역전파에 중간값이 필요한 연산은 순전파 때 그 값을 저장한다. `y = x.pow(2)`이면 `y.grad_fn._saved_self`로 볼 수 있다. 이것이 **학습 시 메모리를 많이 쓰는 이유** 중 하나다.
- **동적 그래프**: 그래프는 반복(iteration)마다 새로 만든다. 그래서 `if`·`for` 같은 파이썬 제어 흐름으로 모양을 바꿀 수 있다.
- **해제**: `retain_graph=False`(기본)이면 backward 후 저장 텐서를 풀어 준다. `retain_graph=True` 없이 두 번 backward하면 오류가 난다.

## 그림으로 보기
```mermaid
flowchart LR
  x["x (잎)"] --> m["곱셈 노드"]
  w["w (잎, requires_grad)"] --> m
  m --> a["덧셈 노드"]
  b["b (잎, requires_grad)"] --> a
  a --> L["손실 L (뿌리)"]
```
```mermaid
flowchart LR
  F["순전파: 연산 + 그래프 기록 + 중간값 저장"] --> B["backward: 뿌리에서 잎으로"]
  B --> G["잎의 .grad에 누적"]
  G --> R["그래프·저장 텐서 해제"]
```

## 예시
```python
import torch
x = torch.tensor(2.0)
w = torch.tensor(3.0, requires_grad=True)
y = w * x            # 연산이 기록됨
print(y.grad_fn)     # <MulBackward0 ...>
print(w.is_leaf, y.is_leaf)   # True False
y.backward()
print(w.grad)        # tensor(2.)  = x
# y.backward()  # 다시 호출하면 오류: 그래프가 이미 해제됨
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 계산 그래프 | 연산의 기록 구조(DAG) |
| [자동 미분](#automatic-differentiation) | 그 기록으로 기울기를 계산하는 기능 |
| [역전파](#backpropagation) | 그래프를 거꾸로 따라가는 알고리즘 |
| 정적 그래프 | 미리 한 번 정의(옛 TensorFlow 1.x 방식, 일반 지식). 동적은 매번 새로 생성 |

## 더 읽을거리
- [PyTorch — Autograd mechanics](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — grad_fn, 잎, 저장 텐서, 동적 그래프(열어서 확인).
