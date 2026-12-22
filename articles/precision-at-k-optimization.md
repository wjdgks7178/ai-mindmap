# precision@k 최적화

> 전체 순위가 아니라 **상위 k개 안에 정답이 들어가는 정도**를 직접 겨냥해 학습하는 방법. WARP 손실이 α_j를 앞쪽 순위에 크게 두어 이를 구현한다.

## 쉽게 말하면
추천에서는 1~2페이지만 보지 100페이지는 안 본다. 그래서 "정답을 1위에 두는 것"이 "정답을 50위에서 49위로 올리는 것"보다 훨씬 중요하다고 학습에 알려 준다.

## 자세히
(Weston, Bengio, Usunier, "WSABIE", IJCAI 2011 §3 기준)
- **순위 손실**: err(f(x), y) = L(rank_y(f(x))), rank_y = 정답 y보다 점수가 같거나 높은 다른 라벨 수. L(k) = Σ_{j=1}^k α_j (α₁ ≥ α₂ ≥ … ≥ 0).
- **α 선택에 따라 최소화 대상이 달라진다**: α_j = 1/(Y−1)이면 **평균 순위**, α₁=1·나머지 0이면 **top-1 정답 비율**, 앞쪽 위치에 큰 α를 주면 **상위 k의 정밀도**.
- **예**: 두 이미지의 정답이 각각 1위와 100위인 함수와 둘 다 50위인 함수를 비교할 때, α=1/(Y−1)은 둘을 같게 보지만 **α_j = 1/j는 앞의 것(precision@1이 더 좋음)을 선호**한다.
- **채택**: OWPC(Usunier 등, 2009)에서 α_j = 1/j가 precision@k에서 최고 성능을 보여 WSABIE도 이 선택을 따른다.
- **의의**: 일반 쌍별 손실([BPR](#bpr-loss))은 모든 순위 위반을 동일하게 보는 반면 WARP는 위치에 따라 가중해 상위 정확도를 높인다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    R["정답 순위 k"] --> L["L(k) = α₁+…+α_k"] --> E["상위일수록 손실 크게 감소"]
```
```mermaid
flowchart TD
    A["α_j = 1/(Y−1): 평균 순위"] --- B["α₁=1: top-1"] --- C["α_j = 1/j: precision@k"]
```

## 예시
```python
alphas = 1.0 / np.arange(1, Y)         # α_j = 1/j
L = np.cumsum(alphas)                   # L(k) = Σ_{j≤k} 1/j
# 순위 1 → L=1, 순위 100 → L≈5.2 (하위 순위일수록 증가량 작음)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| precision@k 최적화 | 상위 k 정확도 겨냥 |
| 평균 순위 최적화 | 모든 순위 동일 가중 |
| [BPR 손실](#bpr-loss) | 쌍별, 위치 무관 |

## 더 읽을거리
- [WSABIE: Scaling Up To Large Vocabulary Image Annotation (IJCAI 2011)](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/37180.pdf) — WARP 손실 정의.
