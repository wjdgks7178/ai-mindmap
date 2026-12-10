# torch.no_grad()

> `torch.no_grad()`는 **기울기 기록을 끄는 모드**로, 옵티마이저 업데이트처럼 추적이 필요 없는 계산에 알맞다. 출력은 이후 일반 grad 모드에서 쓸 수 있다.

## 쉽게 말하면
시험 중 연습장에 풀이 과정을 기록하지 않고 결과만 적는 모드다. 기록 비용이 사라진다.

## 자세히
(PyTorch autograd 노트 직접 확인.)
- 문서의 세 모드: **기본(grad) 모드** — `requires_grad`가 효과를 내는 유일한 모드. **no-grad 모드** — 옵티마이저 업데이트에 적합, 출력은 grad 모드에서 계속 사용 가능. **inference 모드** — 가장 빠르지만 그 텐서는 이후 autograd 기록 계산에 쓸 수 없다([inference_mode](#inference-mode)).
- `eval()`은 Dropout·BatchNorm 같은 모듈 동작을 바꾸며 **기울기 비활성화와 별개**다.
```python
with torch.no_grad():
    pred = model(x)
```

## 그림으로 보기
```mermaid
flowchart TD
  G["grad 모드: 기록"] --> N["no_grad: 기록 안 함"]
  N --> I["inference_mode: 더 빠름, 제약 ↑"]
```

## 예시
검증 루프에서 `model.eval()`과 `torch.no_grad()`를 함께 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| no_grad | 기록 끔, 후속 사용 가능 |
| eval() | 모듈 동작 변경 |

## 더 읽을거리
- [PyTorch: Autograd mechanics (2.15)](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — 2026-12-10 기준 직접 읽음(마지막 약 8,900자 미확인).
