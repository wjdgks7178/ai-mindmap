# 학습 루프의 올바른 순서

> PyTorch 학습 루프의 일반 순서: **순전파 → 손실 → `zero_grad()`(또는 이전에) → `backward()` → `step()`**. 순서가 틀리면 기울기가 섞인다.

## 쉽게 말하면
요리 순서 — 접시를 닦고(zero_grad), 요리하고(forward·backward), 내놓는다(step) — 를 지켜야 한다.

## 자세히
(Autograd 튜토리얼과 zero_grad 문서에 근거한 일반 정리.)
1. `optimizer.zero_grad()` — 이전 기울기 비우기(누적을 쓰는 경우 N번마다).
2. `pred = model(x)`, `loss = criterion(pred, y)` — 순전파와 스칼라 손실.
3. `loss.backward()` — 기울기를 `.grad`에 **누적**.
4. `optimizer.step()` — 파라미터 갱신.
- `zero_grad`를 빼먹으면 이전 배치의 기울기가 더해져 잘못된 업데이트가 된다.
- `step()` 전에 `backward()`가 있어야 하고, `zero_grad` 위치는 `step()` 이후든 다음 루프 처음이든 일관되면 된다.

## 그림으로 보기
```mermaid
flowchart LR
  Z["zero_grad"] --> F["forward + loss"]
  F --> B["backward"]
  B --> S["step"]
  S --> Z
```

## 예시
학습 코드 리뷰 시 가장 먼저 zero_grad 위치와 step 순서를 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 올바른 순서 | 기울기 정확 |
| zero_grad 누락 | 기울기 오염 |

## 더 읽을거리
- [PyTorch Tutorials: Autograd](https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) — 직접 읽음.
- [PyTorch: Optimizer.zero_grad](https://docs.pytorch.org/docs/2.15/generated/torch.optim.Optimizer.zero_grad.html) — 직접 읽음.
