# requires_grad

> 텐서에 붙는 **"이 값의 기울기를 추적할까?" 스위치**다. 켜진 텐서가 관여한 연산만 [계산 그래프](#computational-graph)에 기록되고, 역전파 뒤 `.grad`가 채워진다.

## 쉽게 말하면
시험 공부에서 "내가 바꿀 수 있는 습관"에만 형광펜을 칠하는 것과 같다. 형광펜이 칠해진 항목(requires_grad=True)만 점수에 미친 영향을 따지고, 칠하지 않은 항목은 고정된 조건으로 본다. 형광펜을 많이 칠할수록 기록과 계산이 늘어난다.

## 자세히
(출처: PyTorch 2.15 Autograd mechanics 문서를 열어 확인, 2026-12-05.)
- **기본값**: `False`. 단 `nn.Parameter`로 감싼 텐서(모델 파라미터)는 `True`.
- **순전파 규칙**: 입력 중 **하나라도** requires_grad이면 그 연산은 기록되고 결과도 추적된다(전파).
- **역전파 규칙**: `requires_grad=True`인 **잎 텐서**의 `.grad`에만 기울기가 쌓인다. 비잎 텐서(`grad_fn` 있음)는 항상 `True`로 보인다.
- **고정(freeze)**: `.requires_grad_(False)`. 미세 조정에서 사전학습 층을 얼릴 때 쓴다. `nn.Module.requires_grad_()`는 모듈 전체 파라미터에 한 번에 적용한다.
- **모드 세 가지**: 기본(grad) 모드에서만 이 플래그가 작동한다.
  - `torch.no_grad()`: 그래프에서 연산 제외. 옵티마이저의 파라미터 갱신, 초기화에 쓰이며 결과를 나중에 grad 모드에서 써도 된다.
  - `torch.inference_mode()`: 더 강한 버전. 추가 오버헤드도 생략해 빠르지만, 그 안에서 만든 텐서는 이후 autograd 계산에 못 쓴다. 오류가 나면 no_grad로 바꾼다.
- **`eval()`은 다른 문제**: `model.eval()`은 기울기 계산을 끄지 않는다. Dropout·BatchNorm 동작만 바꾼다. 평가 때는 `eval()`과 `no_grad`/`inference_mode`를 **함께** 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  I["연산 입력들"] --> Q{"하나라도<br/>requires_grad?"}
  Q -->|"예"| R["그래프에 기록 · 결과도 추적"]
  Q -->|"아니오"| N["기록 없음 · 일반 계산"]
  R --> BK["backward 시 잎의 .grad에 누적"]
```
```mermaid
flowchart LR
  A["기본 모드: 학습 순전파"] --> B["no_grad: 파라미터 갱신"]
  B --> C["inference_mode: 평가·서빙"]
```

## 예시
```python
import torch
w = torch.tensor(3.0, requires_grad=True)
x = torch.tensor(2.0)
y = w * x
print(y.requires_grad)      # True (입력 중 하나가 추적 중)
with torch.no_grad():
    z = w * x
print(z.requires_grad)      # False
# 미세 조정: 사전학습 층 고정
# for p in model.backbone.parameters(): p.requires_grad_(False)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| requires_grad | 텐서별 추적 스위치 |
| `no_grad()` | 구역 안 연산을 기록하지 않음 |
| `inference_mode()` | no_grad보다 빠르지만 결과를 학습에 재사용 불가 |
| `model.eval()` | Dropout 등 동작만 변경, 기울기와 무관 |
| [자동 미분](#automatic-differentiation) | 이 플래그를 근거로 추적·계산하는 기능 |

## 더 읽을거리
- [PyTorch — Autograd mechanics](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — requires_grad, 고정, 세 모드, eval과의 차이(열어서 확인).
