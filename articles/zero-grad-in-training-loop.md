# 학습 루프의 zero_grad

> PyTorch는 `backward()`를 부를 때마다 기울기를 `.grad`에 **더한다(덮어쓰지 않는다)**. 그래서 매 반복마다 `zero_grad()`로 비워야 이전 배치의 기울기가 섞이지 않는다.

## 쉽게 말하면
계량컵에 재료를 계속 부으면 눈금이 누적되는 것과 같다. 새 레시피를 시작하기 전에 컵을 비워야 그 레시피의 양만 잰다. `zero_grad()`는 컵을 비우는 동작이다.

## 자세히
(PyTorch "Zeroing out gradients" 레시피 기준)
- **기본 동작**: 기울기는 버퍼에 누적되며 `.backward()`를 호출할 때마다 `.grad`에 더해진다. 비우지 않으면 각 배치의 기울기가 이전 값들 위에 쌓인다.
- **호출 위치**: 반복의 시작, 즉 배치를 불러온 뒤 순전파·역전파·`optimizer.step()` 전에 `optimizer.zero_grad()`. 모델의 모든 파라미터가 옵티마이저에 있다면 `model.zero_grad()`도 같다.
- **직접 계산(스칼라 기울기 가정)**: 배치 기울기가 2, 3, 1일 때 비우지 않으면 `.grad`가 2→5→6으로 쌓이고, 매번 비우면 2, 3, 1이다.
- **누적이 기본값인 이유**: [그래디언트 누적(마이크로배치)](#gradient-accumulation-microbatch)처럼 여러 번 backward한 뒤 한 번 갱신하는 패턴과 [그래프 안의 합산](#gradient-accumulation-in-graph)이 같은 덧셈 규칙 위에 있기 때문. 누적 학습에서는 `zero_grad()`를 *갱신 직후에만* 한다.
- **`set_to_none`**: 이 레시피 페이지에는 언급이 없다(일반 지식으로, 최근 버전의 `zero_grad`는 기울기를 0 텐서 대신 `None`으로 두는 쪽이 기본이라 메모리·속도가 유리하다고 알려져 있으나 확인한 출처는 없다).
- **흔한 버그**: ① `zero_grad` 누락 → 손실이 이상하게 불안정 ② 누적 학습에서 매 배치 zero → 누적 무효 ③ `step` 전에 zero → 기울기 0으로 갱신 안 됨.

## 그림으로 보기
```mermaid
flowchart TD
    A["배치 불러오기"] --> Z["zero_grad()"]
    Z --> F["순전파"]
    F --> B["backward(): .grad에 더함"]
    B --> S["optimizer.step()"]
    S --> A
```

```mermaid
flowchart LR
    N["zero_grad 누락<br/>.grad: 2 → 5 → 6"] --- O["정상<br/>.grad: 2, 3, 1"]
```

## 예시
```python
for x, y in loader:
    opt.zero_grad()          # 1) 비우기
    loss = loss_fn(model(x), y)
    loss.backward()          # 2) 새 기울기 계산
    opt.step()               # 3) 갱신
```
- 교육 포인트: "AI 학습 코드 4줄 루프"의 첫 줄이 사실은 기억을 지우는 줄임을 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `zero_grad()` | 저장된 기울기 초기화 |
| `backward()` | 기울기를 계산해 `.grad`에 **더함** |
| `step()` | `.grad`로 파라미터 갱신 |
| `no_grad()` | 기울기 추적 자체를 끔 |

## 더 읽을거리
- [PyTorch Recipes: Zeroing out gradients](https://docs.pytorch.org/tutorials/recipes/recipes/zeroing_out_gradients.html) — 누적 동작과 호출 위치.
