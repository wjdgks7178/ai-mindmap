# 커스텀 autograd Function

> PyTorch에서 `torch.autograd.Function`을 상속해 **순전파(forward)와 역전파(backward)를 직접 정의**하는 방법. 내장 연산으로 표현하기 어렵거나(외부 라이브러리·CUDA 커널), 기울기를 **일부러 바꾸고** 싶을 때(straight-through estimator 등) 쓴다.

## 쉽게 말하면
자동 계산기(autograd)는 덧셈·곱셈 같은 기본 동작의 "되돌리기 규칙"을 이미 압니다. 새 동작을 만들었는데 계산기가 규칙을 모르면, 여러분이 **"앞으로 갈 때는 이렇게, 돌아올 때는 이렇게"** 두 가지를 직접 써 줘야 합니다.

## 자세히
- **구성**(PyTorch 2.16 확장 노트): `Function`을 상속하고 정적 메서드를 정의한다.
  1. `forward()` — 출력 계산.
  2. `setup_context(ctx, inputs, output)` — 역전파에 필요한 값을 `ctx`에 저장(문서는 이 분리형을 권장: 다른 PyTorch 서브시스템과 더 잘 맞는다).
  3. `backward(ctx, grad_output)` — **입력 개수만큼** 기울기를 반환.
- **ctx 사용**: 텐서는 `ctx.save_for_backward()`로 저장(autograd가 일찍 해제할 수 있다 — [저장된 텐서와 메모리](#autograd-memory-saved-tensors)), 텐서가 아닌 값은 `ctx`에 직접 저장. in-place로 바꾼 입력은 `mark_dirty()`, 기울기가 없는 출력은 `mark_non_differentiable()`.
- **기울기 규칙**: `ctx.needs_input_grad`로 불필요한 계산 생략. 텐서가 아니거나 기울기가 필요 없는 입력엔 `None` 반환. **들어온 `grad_output`을 in-place로 수정하지 말 것**. 이중 미분을 지원하지 않으면 `once_differentiable` 데코레이터.
- **호출**: `MyFunction.apply(...)`. 기본값·키워드 인자를 쓰려면 일반 함수로 감싼다.
- **문서의 예(선형층)**: forward는 `input.mm(weight.t())`(+bias), backward는 `grad_input = grad_output.mm(weight)`, `grad_weight = grad_output.t().mm(input)`, `grad_bias = grad_output.sum(0)` — 앞서 본 [행렬곱의 역전파](#matrix-multiply-backward) 공식 그대로다.
- **검증 필수**: 작성 후 `torch.autograd.gradcheck`를 **double 정밀도 입력**으로 돌려 수치 기울기와 비교한다(문서 예: `eps=1e-6, atol=1e-4`, [gradcheck](#gradcheck-pytorch)).
- **쓰는 곳(일반 사례)**: 양자화의 straight-through estimator(역전파에서 라운딩을 항등으로 취급), 외부 CUDA 커널 연결, 수치적으로 더 안정한 역전파 공식 제공, 메모리 절약용 재계산 구현.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력"] --> F["forward(): 출력 계산"]
  F --> C["setup_context: ctx에 저장"]
  F --> Y["출력"]
  Y -. "기울기 grad_output" .-> B["backward(): 입력별 기울기 반환"]
  C -. "saved_tensors" .-> B
```
```mermaid
flowchart TD
  D["새 연산을 만들었다"] --> Q{"내장 연산의 조합인가?"}
  Q -- "예" --> A["그냥 작성: autograd가 자동 처리"]
  Q -- "아니오" --> E["Function 서브클래스 + gradcheck 검증"]
```

## 예시
- 라운딩 연산을 forward에선 `torch.round`, backward에선 기울기를 그대로 통과(`return grad_output`)시켜 **양자화 학습**에 사용.
- 교육: 선형층을 직접 `Function`으로 쓰고 `nn.Linear`와 기울기가 같은지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `autograd.Function` | forward·backward를 모두 직접 정의 |
| `nn.Module` | 내장 연산의 조합 — backward 자동 |
| `torch.func`/`jax.custom_vjp` | 함수형 프레임워크의 같은 발상 |
| 훅(`register_hook`) | 기울기를 관찰·수정만 — 새 연산을 정의하진 않음 |

## 더 읽을거리
- [Extending PyTorch — PyTorch 2.16 docs](https://docs.pytorch.org/docs/2.16/notes/extending.html) — `Function` 작성법과 gradcheck 예시.
