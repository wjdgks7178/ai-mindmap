# nn.Parameter

> `nn.Parameter`로 감싼 텐서는 **`requires_grad=True`가 기본인 학습 대상 텐서**이며 모듈의 파라미터로 등록된다.

## 쉽게 말하면
학생 명단에 이름이 올라가면 성적 평가 대상이 되는 것처럼, 파라미터로 등록되면 옵티마이저가 업데이트 대상으로 삼는다.

## 자세히
(PyTorch autograd 노트 직접 확인.)
- 문서: `requires_grad`는 `nn.Parameter`로 감싸지 않으면 기본 **False**. 즉 Parameter는 기본 True.
- 모듈이 속성으로 가진 `nn.Parameter`는 `module.parameters()`로 수집되어 옵티마이저에 전달된다(일반 사용).
- 일부를 학습에서 제외하려면 `requires_grad_(False)`로 얼린다.
- 파라미터는 잎 텐서이므로 `.grad`에 기울기가 누적된다([잎 텐서](#leaf-tensor)).

## 그림으로 보기
```mermaid
flowchart TD
  P["nn.Parameter"] --> R["requires_grad=True 기본"]
  R --> O["optimizer가 업데이트"]
```

## 예시
```python
self.w = nn.Parameter(torch.randn(3))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| nn.Parameter | 학습 대상 |
| 일반 텐서 | 기본 학습 제외 |

## 더 읽을거리
- [PyTorch: Autograd mechanics (2.15)](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — 2026-12-10 기준 직접 읽음(마지막 약 8,900자 미확인).
