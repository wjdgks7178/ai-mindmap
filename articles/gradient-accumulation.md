# 그래디언트 누적 (gradient accumulation)

> `backward()`는 기울기를 **`.grad`에 덧셈으로 누적**하므로, 여러 미니배치의 기울기를 모아 큰 배치처럼 업데이트할 수 있다. 하지만 반복마다 비우지 않으면 의도치 않은 누적이 된다.

## 쉽게 말하면
가계부에 지출을 계속 더하는 것이다. 한 달 합계를 내려면 좋지만, 매일 0으로 비우지 않으면 합계가 계속 쌓인다.

## 자세히
(PyTorch Autograd 튜토리얼과 zero_grad 문서를 직접 읽었다.)
- 문서: 역전파 동안 autograd는 각 텐서의 `.grad`에 기울기를 **누적**한다.
- `Optimizer.zero_grad()`는 기본 **`set_to_none=True`** 로 기울기를 `None`으로 설정한다(0으로 채우지 않음). 보통 메모리를 덜 쓰고 학습이 약간 빨라진다. `None`과 0 텐서는 다르게 취급되며 옵티마이저는 0 기울기에는 스텝을 밟지만 `None`이면 **스텝을 건너뛴다.**
- 누적 학습 패턴(일반): N번 `backward()`만 하고 `optimizer.step()`과 `zero_grad()`는 N번마다 한 번.
```python
for i, (x, y) in enumerate(loader):
    loss = criterion(model(x), y) / accum_steps
    loss.backward()
    if (i + 1) % accum_steps == 0:
        optimizer.step(); optimizer.zero_grad()
```

## 그림으로 보기
```mermaid
flowchart LR
  B1["backward 1: .grad += g1"] --> B2["backward 2: .grad += g2"]
  B2 --> S["step()"]
  S --> Z["zero_grad()"]
```

## 예시
GPU 메모리로 배치 16만 가능할 때 4번 누적해 유효 배치 64처럼 학습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 누적 | 큰 배치 효과 |
| zero_grad | 누적 초기화 |

## 더 읽을거리
- [PyTorch Tutorials: Autograd](https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) — 직접 읽음.
- [PyTorch: Optimizer.zero_grad](https://docs.pytorch.org/docs/2.15/generated/torch.optim.Optimizer.zero_grad.html) — 직접 읽음.
