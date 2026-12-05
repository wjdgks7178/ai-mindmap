# 기울기 누적과 zero_grad

> PyTorch의 `.backward()`는 기울기를 `.grad`에 **덮어쓰지 않고 더한다(누적)**. 그래서 학습 루프에서 스텝마다 `optimizer.zero_grad()`로 비워야 현재 배치의 기울기만 쓴다.

## 쉽게 말하면
계산기에서 "=" 대신 "+"만 계속 누르는 것과 같다. 새 계산을 시작하기 전에 C(클리어)를 누르지 않으면 이전 계산 결과가 남아 섞인다. `zero_grad()`가 그 C 버튼이다.

## 자세히
(출처: PyTorch "Zeroing out gradients" 레시피를 열어 확인, 2026-12-05.)
- **누적 동작**: 문서는 기울기가 `.backward()`가 호출될 때마다 버퍼에 누적된다(덮어쓰지 않는다)고 설명한다.
- **`optimizer.zero_grad()`**: 옵티마이저가 관리하는 파라미터의 기울기를 비운다. 모든 모델 파라미터가 그 옵티마이저에 있으면 `model.zero_grad()`도 같다.
- **위치**: 매 반복의 시작, 순전파·역전파 전에 부른다. 순서는 `zero_grad → forward → loss → backward → step`.
- **빼먹으면**: 업데이트가 이전 배치들의 기울기 합으로 이뤄져 가중치가 잘못 갱신된다(문서는 원리를 설명하며, 오류 사례를 직접 보이지는 않는다).
- **의도적 활용(일반 지식)**: 누적 성질을 이용해 **기울기 누적(gradient accumulation)**으로 작은 GPU에서 큰 배치를 흉내 낸다. N번 backward한 뒤 한 번 `step()`하고 `zero_grad()`한다. 손실을 N으로 나눠 평균을 맞추는 것이 보통이다.
- **`set_to_none`(일반 지식, 이 문서에는 없음)**: 최근 PyTorch의 `zero_grad()`는 기본적으로 0으로 채우는 대신 `None`으로 두어 메모리와 속도를 아낀다. 버전별 기본값은 공식 API 문서로 확인할 것.

## 그림으로 보기
```mermaid
flowchart LR
  Z["zero_grad: 비우기"] --> F["순전파·손실"]
  F --> B["backward: .grad에 더함"]
  B --> S["step: 가중치 갱신"]
  S --> Z
```
```mermaid
flowchart TD
  A["배치 1 backward"] --> C["배치 2 backward"]
  C --> D["배치 3 backward"]
  D --> E["step 한 번 + zero_grad"]
  E --> F["효과: 3배 큰 배치"]
```

## 예시
```python
for i, (x, y) in enumerate(loader):
    loss = criterion(net(x), y) / 4      # 누적 4번이라 4로 나눔
    loss.backward()                      # 기울기가 계속 더해짐
    if (i + 1) % 4 == 0:
        optimizer.step()
        optimizer.zero_grad()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `zero_grad()` | 기울기 비우기(스텝 사이) |
| `step()` | 기울기로 가중치 갱신 |
| 기울기 누적 | 여러 backward를 모아 한 번 갱신(큰 배치 효과) |
| [requires_grad](#requires-grad) | 기울기를 추적할지 여부(비우기와 별개) |
| [자동 미분](#automatic-differentiation) | 기울기를 계산하는 기능 |

## 더 읽을거리
- [PyTorch — Zeroing out gradients](https://docs.pytorch.org/tutorials/recipes/recipes/zeroing_out_gradients.html) — 누적 동작과 학습 루프 위치(열어서 확인).
