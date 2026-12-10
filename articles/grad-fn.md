# grad_fn

> PyTorch 텐서의 **`.grad_fn`은 그 텐서가 만들어진 연산을 가리키는, 역전파 그래프로 들어가는 입구**다. 순전파가 값을 계산하며 이 그래프를 만든다.

## 쉽게 말하면
요리 레시피 노트에서 "이 결과물은 어떤 조리 단계로 만들었는지"를 거꾸로 따라가게 해 주는 표지다.

## 자세히
(PyTorch autograd 노트 직접 확인.)
- Autograd는 연산의 **방향 비순환 그래프(DAG)** 를 기록한다. 잎(leaf)은 입력, 루트는 출력이며 **연쇄 법칙**으로 그래프를 거꾸로 따라 기울기를 계산한다(역방향 자동 미분).
- 각 텐서의 `.grad_fn`은 역전파 그래프의 진입점이며, 순전파가 값을 계산하는 동안 이 그래프가 만들어진다.
- 잎 텐서(직접 만든 텐서)는 `grad_fn`이 `None`이다(일반 성질).
```python
x = torch.ones(2, requires_grad=True)
y = (x * 2).sum()
print(y.grad_fn)  # <SumBackward0 ...>
```

## 그림으로 보기
```mermaid
flowchart LR
  X["x (leaf)"] --> M["mul"]
  M --> S["sum"]
  S --> Y["y.grad_fn → SumBackward"]
```

## 예시
`y.grad_fn.next_functions`로 그래프를 거슬러 올라가 확인할 수 있다(일반 사용).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| grad_fn | 만든 연산(역전파용) |
| requires_grad | 추적 여부 |

## 더 읽을거리
- [PyTorch: Autograd mechanics (2.15)](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — 2026-12-10 기준 직접 읽음(마지막 약 8,900자 미확인).
