# set_to_none 옵션

> `zero_grad(set_to_none=True)`는 **기울기를 0으로 채우지 않고 `None`으로 만든다.** 문서 기준 이것이 기본값이며 메모리 절약과 약간의 속도 향상이 있다.

## 쉽게 말하면
칠판을 지우는 것(0으로 채움)과 칠판 자체를 치워 버리는 것(None)의 차이다. 치우면 공간을 아낀다.

## 자세히
(PyTorch Optimizer.zero_grad 문서 직접 확인.)
- 기본 `set_to_none=True`: 각 파라미터의 `.grad`를 `None`으로. **메모리를 덜 쓰고** 학습이 **약간** 빨라질 수 있다.
- 주의: 기울기를 읽어 직접 가공하는 코드는 `None`과 0 텐서를 다르게 취급한다. 역전파 후에도 기울기를 받지 못한 파라미터는 `.grad`가 `None`임이 보장된다.
- **옵티마이저 스텝**: 0 기울기는 스텝이 적용되지만 `None` 기울기는 스텝을 **건너뛴다**(모멘텀·가중치 감쇠 있는 옵티마이저에서 차이가 날 수 있음 — 일반 설명).

## 그림으로 보기
```mermaid
flowchart TD
  A["zero_grad(set_to_none=True)"] --> N[".grad = None"]
  B["zero_grad(set_to_none=False)"] --> Z[".grad = 0 텐서"]
```

## 예시
`.grad`를 직접 읽는 로깅 코드는 None 가능성을 처리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| None | 메모리 절약, 스텝 건너뜀 |
| 0 텐서 | 메모리 유지, 스텝 적용 |

## 더 읽을거리
- [PyTorch: Optimizer.zero_grad](https://docs.pytorch.org/docs/2.15/generated/torch.optim.Optimizer.zero_grad.html) — 직접 읽음.
