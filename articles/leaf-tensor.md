# 잎 텐서 (leaf tensor)

> 계산 그래프에서 **다른 연산의 결과가 아닌 입력 텐서**. `requires_grad`가 의미 있는 것은 잎뿐이며 잎만 `.grad`에 기울기가 누적된다.

## 쉽게 말하면
나무의 잎은 가지 끝에 달린 최종 입력이다. 기울기는 줄기를 타고 내려와 잎에 모인다.

## 자세히
(PyTorch autograd 노트 직접 확인.)
- 문서: `requires_grad`는 `nn.Parameter`로 감싸지 않으면 기본 **False**. **잎 텐서만** `requires_grad`가 의미를 가지며, 이것이 설정된 잎만 `.grad`에 **누적**된다.
- 모델 일부를 얼리려면 `requires_grad_(False)`.
- 중간 결과(비잎)의 기울기를 보려면 일반적으로 `retain_grad()`가 필요하다(일반 지식, 이 노트 앞부분에서 확인하지 않음).
- 가중치는 `nn.Parameter`로 선언되어 잎이 된다([nn.Parameter](#nn-parameter)).

## 그림으로 보기
```mermaid
flowchart TD
  W["w (leaf, requires_grad)"] --> L["loss"]
  X["입력 x"] --> L
  L --> G["backward → w.grad 누적"]
```

## 예시
학습 가능한 가중치 w는 잎, 입력 데이터 x는 requires_grad=False 잎.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 잎 | 입력, .grad 누적 |
| 비잎 | 중간 결과 |

## 더 읽을거리
- [PyTorch: Autograd mechanics (2.15)](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — 2026-12-10 기준 직접 읽음(마지막 약 8,900자 미확인).
