# inference_mode

> `torch.inference_mode()`는 **가장 빠른 추론용 모드**이지만 그 안에서 만든 텐서는 **이후 autograd가 기록하는 계산에 쓸 수 없다.**

## 쉽게 말하면
완전 방음된 연주실에서는 녹음 장비(autograd) 연결이 아예 끊겨, 나중에 그 소리를 편집 장비로 가져갈 수 없는 것과 같다.

## 자세히
(PyTorch autograd 노트 직접 확인.)
- 문서: inference 모드는 가장 빠르지만 그 텐서는 **이후 autograd 기록 계산에 사용할 수 없다**. no-grad는 출력이 grad 모드에서 계속 쓰일 수 있다.
- 선택: 순수 추론·서빙 → inference_mode, 옵티마이저 스텝처럼 결과를 이후 학습 계산에 쓸 수 있어야 하면 no_grad.
```python
with torch.inference_mode():
    out = model(x)
```

## 그림으로 보기
```mermaid
flowchart LR
  I["inference_mode"] --> O["빠름"]
  I --> X["출력을 이후 autograd 계산에 사용 불가"]
```

## 예시
서빙 코드는 inference_mode, 학습 중 평가 후 계속 학습하는 코드는 no_grad.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| inference_mode | 최고속, 후속 학습 계산 불가 |
| no_grad | 약간 느림, 후속 사용 가능 |

## 더 읽을거리
- [PyTorch: Autograd mechanics (2.15)](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — 2026-12-10 기준 직접 읽음(마지막 약 8,900자 미확인).
