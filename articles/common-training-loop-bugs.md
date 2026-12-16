# 학습 루프 흔한 버그

> 딥러닝 학습 루프에서 자주 생기는 실수: **기울기 초기화 누락(zero_grad)**, 순서 오류, 손실이 줄지 않는 증상 등. 코드가 에러 없이 돌아도 학습이 조용히 망가지는 경우가 많다.

## 쉽게 말하면
계산기에서 이전 계산 결과를 지우지 않고 다음 계산을 이어 하면 값이 누적돼 엉뚱한 답이 나온다. 학습 루프에서 기울기를 매번 지우지 않으면 같은 일이 벌어진다.

## 자세히
- **기울기 누적(PyTorch 문서, 열람 2026-12)**: "기본적으로 `.backward()`를 호출할 때마다 기울기는 버퍼에 **누적**되고(덮어쓰이지 않고) 있다." 이전 반복의 기울기가 남는다. 문서 예제의 순서는 `optimizer.zero_grad()` → 순전파·손실 → `loss.backward()` → `optimizer.step()`. `model.zero_grad()`는 모델 모든 파라미터가 해당 옵티마이저에 있으면 `optimizer.zero_grad()`와 같다고 한다. (문서는 zero_grad를 빼먹었을 때의 결과·set_to_none 기본값은 직접 다루지 않는다.)
- **직접 실험(파이썬, 단순 모델 `loss=(w·x−t)²`, x=2, t=4, lr=0.05)**:
  - **매번 초기화**: 기울기 −16.0 → −9.6 → −5.76 → −3.456, w가 0.8 → 1.28 → 1.568 → 1.741로 **목표 w=2에 부드럽게 접근**.
  - **초기화 누락**: 누적 기울기 −16.0 → −25.6 → −24.96 → −14.336, w가 0.8 → **2.08(목표 넘음)** → 3.328 → **4.045(크게 지나침)**. 실제 기울기는 작아졌는데 과거 합이 남아 **오버슈트하고 진동**한다.
- **다른 흔한 버그(제안, 일반 지식)**: ① `backward()` 전에 `step()` 호출 같은 순서 오류 ② 평가 때 `model.eval()`·`torch.no_grad()` 누락 ③ 손실을 평균하지 않고 합해 학습률 효과가 배치 크기에 의존 ④ 데이터 섞기(shuffle) 누락 ⑤ 입력·라벨 정렬 오류(라벨 누수) ⑥ 학습률 과대([허용 학습률 범위](#learning-rate-range)).
- **일부러 누적(그래디언트 누적)**: 큰 배치를 흉내 내려면 여러 번 `backward()` 후 한 번 `step()`·`zero_grad()` — 이 경우에는 누적이 의도.
- **점검 요령(제안)**: ① 아주 작은 데이터(8개)에 과적합이 되는지 먼저 확인 ② 첫 몇 스텝의 손실·기울기 크기 출력 ③ 손실이 NaN이면 학습률·스케일링([동적 손실 스케일링](#dynamic-loss-scaling)) 점검.

## 그림으로 보기
```mermaid
flowchart LR
  Z["zero_grad"] --> F["순전파·손실"] --> B["backward"] --> S["step"]
  S --> Z
```
```mermaid
flowchart TD
  N["zero_grad 누락"] --> A["기울기 누적"] --> O["오버슈트·진동·발산"]
```

## 예시
```python
for x, t in loader:
    opt.zero_grad()
    loss = loss_fn(model(x), t)
    loss.backward()
    opt.step()
```
- 교육 활용: 누적 기울기 때문에 w가 목표를 지나치는 표를 직접 계산.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| zero_grad | 이전 기울기 지우기 |
| 그래디언트 누적(의도) | 여러 배치 기울기를 합산 |
| [zero_grad 위치](#zero-grad-in-training-loop) | 루프 안 순서 문제 |
| 과적합 | 학습 데이터에 지나치게 맞음(별개 문제) |

## 더 읽을거리
- [PyTorch recipe: Zeroing out gradients](https://docs.pytorch.org/tutorials/recipes/recipes/zeroing_out_gradients.html) — 누적 기본 동작.
