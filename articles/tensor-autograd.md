# 텐서 단위 자동 미분

> 스칼라 하나씩 기록하던 자동 미분 엔진을 **텐서(다차원 배열)** 단위로 확장한 것. PyTorch의 `autograd`가 대표이며, 연산마다 기록한 `grad_fn`으로 벡터-야코비 곱을 계산한다.

## 쉽게 말하면
스칼라 엔진이 영수증 한 줄(숫자 하나)씩 적는다면, 텐서 엔진은 "품목 1,000개를 묶음 한 줄"로 적는다. 장부 구조는 같고 한 줄이 가리키는 단위만 커졌다. 그래서 GPU가 한꺼번에 처리할 수 있다.

## 자세히
(PyTorch Autograd 튜토리얼 기준)
- **추적**: `requires_grad=True`인 텐서의 연산이 기록된다. 연산 입력 중 하나라도 `requires_grad`면 출력도 기울기를 요구한다.
- **그래프**: `Function` 객체로 이루어진 DAG. 입력 텐서가 리프, 출력이 루트이며 각 결과는 `grad_fn`을 가진다.
- **`backward()`**: 루트에서 리프로 연쇄 법칙을 적용하고 리프의 `.grad`에 **누적**한다([그래프 내 누적](#gradient-accumulation-in-graph)).
- **스칼라 vs 벡터**: 스칼라 손실은 인자 없이 호출. 출력이 벡터면 같은 모양의 `gradient` 텐서를 줘야 하며 이것이 VJP의 벡터 v다(Jᵀ·v). 야코비 행렬 전체는 만들지 않는다 → [순·역방향 비교](#reverse-mode-vs-forward-mode-ad).
- **동적 그래프**: 매 순전파마다 그래프를 새로 만들어 제어 흐름(if·반복)이 바뀌어도 된다.
- **끄기**: `requires_grad=False`(동결), `torch.no_grad()`(추론, 메모리 절약).
- **텐서로 확장되는 이유**: 행렬곱의 로컬 기울기는 전치 행렬 곱 형태다([로컬 규칙](#local-derivative-rules)의 일반화). 스칼라 엔진 대비 수천 배 빠르고 메모리 중간값 저장이 관건이다.

## 그림으로 보기
```mermaid
flowchart LR
    W["W: requires_grad<br/>리프"] --> MM["matmul<br/>grad_fn=MmBackward"]
    X["x: 입력"] --> MM
    MM --> L["loss: 루트"]
    L -.->|"backward()"| MM
    MM -.->|".grad 누적"| W
```

```mermaid
flowchart TD
    F["순전파 실행"] --> G["그래프 기록"]
    G --> B["backward: 기울기 계산"]
    B --> D["그래프 해제"]
    D --> F
```

## 예시
```python
import torch
w = torch.randn(3, requires_grad=True)
x = torch.tensor([1., 2., 3.])
loss = (w * x).sum()
loss.backward()
print(w.grad)          # tensor([1., 2., 3.]) = x
with torch.no_grad():
    y = w * x          # 기록 없음 (추론)
```
- 벡터 출력: `y.backward(torch.ones_like(y))` 또는 `y.sum().backward()`.
- 교육 포인트: "학습"은 순전파→backward→옵티마이저 한 걸음의 반복임을 코드 5줄로 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [스칼라 엔진](#micro-autograd) | 교육용, 숫자 하나 단위 |
| 텐서 autograd | 배열 단위, GPU, VJP |
| [그래디언트 체크](#gradient-checking) | autograd 결과를 수치로 검증 |
| `no_grad` | 추적 끔(추론용) |

## 더 읽을거리
- [PyTorch: A Gentle Introduction to torch.autograd](https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) — 요구·그래프·backward·동결.
