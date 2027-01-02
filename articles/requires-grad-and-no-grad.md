# requires_grad와 no_grad

> PyTorch autograd에서 **어떤 텐서의 기울기를 추적할지** 정하는 스위치들. `requires_grad`는 텐서 단위 표시, `no_grad`·`inference_mode`는 코드 구간 단위로 **기록을 끄는** 모드다. 추론·평가 때 메모리와 시간을 아끼고, 일부 층을 얼리는 데 쓴다.

## 쉽게 말하면
회의 녹음에 비유하면, `requires_grad`는 **"이 발언자의 말은 녹음해라"** 표시이고, `no_grad`는 **방 전체의 녹음 버튼을 잠깐 끄는 것**입니다. 녹음(연산 기록)을 안 하면 저장 공간(메모리)을 아끼지만, 나중에 "왜 그렇게 계산됐지?"를 거슬러 올라갈 수 없습니다.

## 자세히
(PyTorch 2.16 autograd 노트 기준)
- **`requires_grad`**: 기본값은 False이고 `nn.Parameter`로 감싸면 True. 주로 **리프 텐서**에 의미가 있고, 리프가 아닌 텐서는 입력에 따라 자동 결정된다.
- **전파 규칙**: 연산의 입력 중 **하나라도** requires_grad이면 그 연산은 역전파 그래프에 기록되고 출력도 추적된다. `.backward()`에서는 `requires_grad=True`인 **리프**의 `.grad`에만 기울기가 쌓인다.
- **얼리기(freeze)**: 파라미터에 `.requires_grad_(False)`를 부르면 기울기 계산이 멈춘다. `nn.Module.requires_grad_()`는 모듈의 모든 파라미터에 적용된다(파인튜닝에서 사전학습 층을 고정할 때).
- **`no_grad` 모드**: requires_grad 입력이 있어도 연산이 **그래프에 기록되지 않는다**. 결과는 나중에 grad 모드에서 쓸 수 있다(문서 예: 옵티마이저의 가중치 갱신).
- **`inference_mode`**: no_grad의 **더 강한 버전**으로 더 빠를 수 있다. autograd와 상호작용이 전혀 없는 계산에만 쓰며, 이 모드에서 만든 텐서는 **종료 후 autograd 추적 계산에 쓸 수 없다**.
- **`eval()`과는 별개**: `model.eval()`은 기울기를 끄지 **않는다**. 문서는 no-grad·inference 모드와 "완전히 직교"한다고 하며, Dropout·BatchNorm처럼 모드에 따라 다르게 동작하는 층에만 영향을 준다. 그래서 평가 시에는 보통 **둘 다** 쓴다: `model.eval()` + `with torch.no_grad():`.
- **메모리 효과**: 기록을 안 하면 역전파용 중간값을 저장하지 않아 메모리가 크게 준다([저장된 텐서와 autograd 메모리](#autograd-memory-saved-tensors)).
- **이 루틴 환경에는 torch가 없어 코드를 직접 실행하지 못했다**(문서 서술만 정리).

## 그림으로 보기
```mermaid
flowchart TD
  Op["연산 실행"] --> Q{"no_grad/inference 모드인가?"}
  Q -- "예" --> N["기록 안 함: 그래프 없음, 메모리 절약"]
  Q -- "아니오" --> R{"입력 중 requires_grad=True가 있나?"}
  R -- "예" --> G["그래프에 기록, 출력도 추적"]
  R -- "아니오" --> N2["기록 안 함"]
```
```mermaid
flowchart LR
  E["평가 단계"] --> A["model.eval(): Dropout·BN 동작 변경"]
  E --> B["torch.no_grad(): 기울기 기록 끔"]
  A --> C["둘은 별개 — 보통 함께 사용"]
  B --> C
```

## 예시
- 검증 루프: `model.eval()`; `with torch.no_grad(): for x, y in val_loader: ...`.
- 파인튜닝: `for p in model.backbone.parameters(): p.requires_grad_(False)`로 백본을 얼리고 헤드만 학습.
- 교육: 같은 연산을 no_grad 안팎에서 실행해 `.requires_grad`와 `.grad_fn`이 어떻게 다른지 출력해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `requires_grad` | 텐서별 추적 표시(입력에 하나라도 있으면 출력도 추적) |
| `no_grad` | 구간 안 연산을 그래프에 기록하지 않음 |
| `inference_mode` | no_grad보다 강함, 종료 후 autograd 사용 제한 |
| `model.eval()` | Dropout·BN 동작 변경만 — 기울기와 무관 |

## 더 읽을거리
- [Autograd mechanics — PyTorch 2.16 docs](https://docs.pytorch.org/docs/2.16/notes/autograd.html) — requires_grad, no-grad, inference mode, eval 모드 설명.
