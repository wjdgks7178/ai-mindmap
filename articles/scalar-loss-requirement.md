# 스칼라 손실이 필요한 이유

> `backward()`는 출력이 **스칼라일 때 기본으로 동작**한다. 출력이 벡터면 `gradient` 인자(같은 모양의 벡터)를 주거나 `.sum()`으로 스칼라로 만든다.

## 쉽게 말하면
점수 하나로 순위를 매기려면 여러 과목 점수를 합쳐 한 값으로 만들어야 한다. 아니면 과목별 가중치를 따로 줘야 한다.

## 자세히
(PyTorch Autograd 튜토리얼 직접 확인.)
- 문서: "Q가 벡터이므로 `Q.backward()`에 `gradient` 인자를 **명시적으로 전달해야** 한다." 이 인자는 Q와 **같은 모양**이며 dQ/dQ = 1을 나타낸다.
```python
external_grad = torch.tensor([1., 1.])
Q.backward(gradient=external_grad)
```
- 대안: 벡터를 스칼라로 합산 — `Q.sum().backward()`.
- 이유(수학): torch.autograd는 **벡터-야코비안 곱 엔진**이며, 스칼라 함수의 기울기 v와 곱한 Jᵀ·v가 연쇄 법칙의 결과다. 손실이 스칼라이면 v = 1로 충분하다.

## 그림으로 보기
```mermaid
flowchart TD
  L["스칼라 손실"] --> B["loss.backward()"]
  Q["벡터 출력"] --> G["gradient=v 인자 또는 .sum()"]
```

## 예시
분류 손실은 배치 평균 스칼라로 만들고 `loss.backward()`를 호출한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스칼라 | v=1로 바로 |
| 벡터 | gradient 인자 필요 |

## 더 읽을거리
- [PyTorch Tutorials: Autograd](https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) — 직접 읽음.
