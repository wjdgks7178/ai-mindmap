# 이중 볼록 최적화

> 변수를 두 묶음(x, y)으로 나눴을 때 **하나를 고정하면 다른 하나에 대해 볼록**인 문제. 행렬 분해(사용자 행렬 X, 아이템 행렬 Y)가 대표 사례다.

## 쉽게 말하면
두 사람이 함께 매듭을 푼다. 한 사람이 가만히 있으면 다른 사람은 풀기 쉬운 문제(볼록)다. 그래서 번갈아 한 명씩 풀면 되지만, 둘이 동시에 움직이면 복잡해진다.

## 자세히
(Wikipedia "Biconvex optimization" 기준)
- **이중 볼록 함수**: f(x, y)가 x를 고정하면 y에 대해 볼록이고, y를 고정하면 x에 대해 볼록.
- **교대 볼록 탐색(Alternating Convex Search)**: 한 변수 고정 → 볼록 문제 풀기 → 다른 변수 갱신을 반복. 전역 최적을 보장하지는 않으며 보통 **부분 최적(partial optimum)** 에 도달한다. 전역 최적을 찾는 방법도 존재한다고 문서는 서술.
- **추천과의 연결(해석)**: 행렬 분해 손실 ‖R − XYᵀ‖² + 정규화는 X와 Y 각각에 대해 볼록(최소제곱)이지만 함께는 볼록이 아니다. ALS가 정확히 교대 볼록 탐색이다([신뢰도 가중 ALS](#confidence-weighted-als)).
- **실무**: 초기값에 따라 다른 지점에 수렴할 수 있어 여러 시드를 시험한다(해석).
- 각 부분 문제의 해는 [릿지 회귀의 닫힌 해](#ridge-regression-closed-form)와 같은 형태다.

## 그림으로 보기
```mermaid
flowchart LR
    A["Y 고정"] --> B["X 최적화 (볼록)"] --> C["X 고정"] --> D["Y 최적화 (볼록)"] --> A
```
```mermaid
flowchart TD
    F["f(x,y)"] --> G["x 고정 시 볼록"]
    F --> H["y 고정 시 볼록"]
    F --> I["전체는 비볼록 가능"]
```

## 예시
```python
for _ in range(10):
    X = solve_ridge(Y, R)       # Y 고정, X의 닫힌 해
    Y = solve_ridge(X, R.T)     # X 고정, Y의 닫힌 해
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 볼록 최적화 | 전체 볼록, 전역 최적 보장 |
| 이중 볼록 | 한쪽 고정 시 볼록, 부분 최적 |
| 비볼록 | 일반적 어려움 |

## 더 읽을거리
- [Biconvex optimization (Wikipedia)](https://en.wikipedia.org/wiki/Biconvex_optimization) — 정의와 교대 탐색.
