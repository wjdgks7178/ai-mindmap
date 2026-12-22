# OWPC 손실

> Ordered Weighted Pairwise Classification. 정답 라벨보다 앞선 위반 라벨들에 **순서에 따라 α_j를 가중 합산**하는 순위 손실 계열로, α_j=1/j 선택이 precision@k에서 좋았다(Usunier 등, 2009).

## 쉽게 말하면
정답이 몇 위인지에 따라 벌점이 달라지는 채점표다. 1위에서 2위로 밀리는 벌점이 50위에서 51위로 밀리는 벌점보다 훨씬 크게 설계된다.

## 자세히
(WSABIE 논문 §3 기준)
- **정의**: 손실 = L(rank_y), L(k)=Σ_{j≤k} α_j, α₁≥α₂≥…≥0. 모든 위반 쌍의 이진 분류 손실을 순서 가중으로 합친 형태.
- **α 설계**: 균등 α는 평균 순위, α₁만 1이면 top-1, 앞쪽에 큰 α면 상위 k 정밀도.
- **Usunier 등(2009)**: OWPC를 **SVMstruct** 형식으로 소규모 텍스트 검색 데이터에 학습시켰고 α_j=1/j가 precision@k에서 최고 성능.
- **WARP와 관계**: WARP는 같은 손실 계열을 확률적 샘플링과 SGD로 근사해 **임의의 미분 가능 모델**(임베딩 포함)과 **데이터가 메모리에 안 맞는 온라인 학습**에 적용한 것. OWPC는 SVMstruct 형식에 묶여 임베딩 모델 학습이 어렵다고 논문이 대비한다.
- 순서 가중 쌍별 손실의 전통은 랭킹 학습의 [쌍별 손실](#pointwise-vs-pairwise-loss)과 연결된다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    V["위반 라벨 k개"] --> A["α₁+α₂+…+α_k"] --> L["OWPC 손실"]
```
```mermaid
flowchart TD
    O["OWPC: SVMstruct, 소규모"] --> W["WARP: SGD+샘플링, 대규모·임베딩"]
```

## 예시
α_j = 1/j일 때 정답이 1위(k=0) → 0, 2위(k=1) → 1, 3위(k=2) → 1.5, 11위(k=10) → ≈2.93. 순위가 내려갈수록 증가폭이 줄어든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OWPC | 순서 가중 쌍별 분류(SVMstruct) |
| [WARP](#rank-approximation-sampling) | OWPC를 샘플링+SGD로 근사 |
| 균등 쌍별 손실 | 순위 위치 무관 |

## 더 읽을거리
- [WSABIE (IJCAI 2011)](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/37180.pdf) — OWPC와 α_j=1/j.
