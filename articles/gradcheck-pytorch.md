# torch.autograd.gradcheck

> PyTorch가 제공하는 **기울기 검증 함수**. 작은 변화로 계산한 **수치 기울기**와 자동 미분이 낸 **해석적 기울기**를 비교해, 직접 만든 연산(`autograd.Function`)의 backward가 맞는지 확인한다.

## 쉽게 말하면
계산기로 구한 답이 맞는지 **손으로 대충 어림**해 보는 검산과 같습니다. 어림(수치 기울기)은 느리고 정확도가 낮지만 독립적이라, 두 값이 거의 같으면 정교한 계산(backward)도 믿을 수 있습니다.

## 자세히
- **시그니처**(PyTorch 2.16 문서): `gradcheck(func, inputs, *, eps=1e-06, atol=1e-05, rtol=0.001, raise_exception=True, ..., fast_mode=False)`. 통과하면 `True`.
- **입력 조건**: 부동소수 또는 복소수 텐서이고 `requires_grad=True`여야 한다. 문서는 "기본값은 **배정밀도(double)** 입력에 맞춰져 있다"며 `FloatTensor` 같은 저정밀도에선 실패할 가능성이 높다고 경고한다.
- **비교 방식**: 유한차분으로 만든 수치 야코비안과 해석적 야코비안을 `allclose`로 비교. 복소수 출력은 실수부·허수부를 별개 실수 함수로 검사.
- **옵션**: `eps`=섭동 크기(1e-6), `atol`·`rtol`=허용 오차(1e-5, 1e-3), `raise_exception=True`=실패 시 예외(디버깅에 유리), `check_forward_ad` 등 추가 검사는 기본 꺼짐, `fast_mode`는 실수→실수 함수에만 적용. 이차 미분 검증용 `gradgradcheck`도 있다(이 글에선 문서 확인 못 함).
- **왜 double인가(직접 계산, numpy, 2027-01-02)**: f(x)=tanh²(x), x=0.7, 중심차분 eps=1e-6. 해석 기울기 0.767232. float32 수치 기울기 0.745058(상대오차 **2.9%**), float64는 0.767232(상대오차 **1.1e-11**). 작은 eps로 뺀 두 값이 float32 정밀도(약 7자리)에 묻혀 사라지기 때문이다.
- **쓰는 법**: 
  ```python
  import torch
  from torch.autograd import gradcheck
  x = torch.randn(3, 4, dtype=torch.double, requires_grad=True)
  assert gradcheck(torch.nn.functional.softplus, (x,), eps=1e-6, atol=1e-4)
  ```
  (문서의 요건에 맞춘 사용 예. 이 루틴 환경엔 torch가 없어 실행은 못 했다.)
- **주의**: ReLU·max처럼 **꺾이는 점**에서는 수치·해석이 정당하게 다를 수 있고, 난수·비결정 연산은 `nondet_tol`이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  F["사용자 정의 연산 f"] --> N["수치 야코비안: (f(x+ε)-f(x-ε))/2ε"]
  F --> A["해석 야코비안: backward 결과"]
  N --> C{"allclose? atol·rtol"}
  A --> C
  C -- "예" --> OK["True: backward 신뢰"]
  C -- "아니오" --> ER["예외: backward 수정"]
```
```mermaid
flowchart TD
  I["입력 dtype"] --> D{"double?"}
  D -- "예" --> G["기본 허용오차로 안정 판정"]
  D -- "아니오" --> B["반올림 오차로 오탐 가능"]
```

## 예시
- 새 활성화 함수를 `autograd.Function`으로 구현 → 텐서를 double로 만들어 `gradcheck`를 테스트 코드에 넣는다.
- 교육: 같은 함수를 float32/float64로 검사해 정밀도에 따른 결과 차이를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| gradcheck | 수치 기울기 ↔ 자동미분 기울기 비교(검증) |
| [기울기 검증](#gradient-checking) | 같은 아이디어의 일반 개념 |
| 자동 미분 | 기울기를 **계산**하는 방법 — 검증 대상 |
| 단위 테스트 | 일반 기능 확인 — gradcheck는 미분 정확성 전용 |

## 더 읽을거리
- [torch.autograd.gradcheck.gradcheck (PyTorch 2.16 docs)](https://docs.pytorch.org/docs/2.16/generated/torch.autograd.gradcheck.gradcheck.html) — 시그니처·기본값·double 요건.
