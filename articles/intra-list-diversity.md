# 목록 내 다양성

> 추천 목록 하나 안에서 **항목들이 서로 얼마나 다른가**를 재는 지표. 보통 목록 안 모든 쌍의 거리 평균(ILD)으로 정의한다.

## 쉽게 말하면
영화 5편을 추천받았는데 전부 같은 시리즈의 속편이면 "다양하지 않다". 추천 목록의 항목을 둘씩 짝지어 "얼마나 다른가"를 재고 평균을 낸 값이 ILD다. 값이 클수록 서로 다른 것이 섞여 있다.

## 자세히
(Ohsaka, "A Critical Reexamination of Intra-List Distance and Dispersion", SIGIR 2023, arXiv 2305.13801 본문 확인)
- **ILD**: ILD(S) = (1 / C(|S|,2)) · Σ d(i,j) (서로 다른 쌍에 대해). 거리 d는 장르 벡터의 코사인 거리, 임베딩 거리 등 임의로 고른다. 기원은 Smyth & McClave(2001), Ziegler 외(2005, 주제 다양화 — 목록의 평균 쌍별 **유사도** ILS를 낮춰 다양성을 올림)로 인용된다. 검색 결과 기준 표기이며 원문 식은 열람하지 못했다.
- **분산도(dispersion)**: disp(S) = min d(i,j), 즉 가장 가까운 두 항목 사이의 거리(최악의 경우를 본다).
- **ILD의 함정**(Ohsaka): ILD를 최대화하면 서로 멀리 떨어진 **두 무리**를 골라 각 무리 안에 거의 똑같은 항목을 넣는 해가 나올 수 있다. 분산도는 항목을 고르게 퍼뜨리지만 멀리 있는 쌍을 못 본다. 장르 집합이 같은 두 항목이 있으면 0이 되기도 한다. 저자 결론: **ILD는 거리 기반 다양성을 평가하거나 높이는 데 적절하지 않고**, 분산도는 높이는 데는 쓸 만하나 측정에는 부적절. 둘을 잇는 Gaussian ILD(GILD, 대역폭 σ→∞이면 ILD, σ→0이면 분산도)를 제안한다.
- **수치(논문)**: ML-1M 피드백에서 ILD로 고른 집합의 분산도 점수 비율 0.424, 분산도로 고른 집합의 ILD 비율 0.941. 추천 실험에서 분산도(λ=0.2)와 GILD(λ=0.7)는 평균 nDCG 0.457 vs 0.445로 비슷했다.
- **직접 계산한 1차원 장난감**(거리=|x−y|): 두 무리 [0, 0.01, 1, 0.99]는 ILD 0.663·분산도 0.010, 고르게 퍼진 [0, 0.33, 0.66, 1]는 ILD 0.555·분산도 0.330. ILD는 중복이 있는 쪽을 더 높게 쳐 준다.
- **실무 요령(해석)**: ILD 하나로 판단하지 않고, 최소 거리·카테고리 개수·사용자 평가를 함께 본다.

## 그림으로 보기
```mermaid
flowchart LR
    L["추천 목록 k개"] --> P["모든 쌍 C(k,2)개"]
    P --> D["각 쌍의 거리 d(i,j)"]
    D --> A["평균 = ILD"]
    D --> M["최솟값 = 분산도"]
```
```mermaid
flowchart TD
    G["ILD를 최대화"] --> T["양 극단 두 무리 선택"]
    T --> R["무리 안에는 거의 같은 항목"]
```

## 예시
```python
import itertools, numpy as np
def ild(items, dist):
    pairs = list(itertools.combinations(items, 2))
    return np.mean([dist(a, b) for a, b in pairs])
```
영화 목록의 d를 장르 원핫의 코사인 거리로 두면, 전부 액션이면 ILD≈0, 장르가 섞이면 커진다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ILD | 쌍별 거리 평균 |
| 분산도 | 쌍별 거리 최솟값 |
| [카탈로그 커버리지](#catalog-coverage-metric) | 여러 사용자 목록을 합친 항목 비율 |
| [참신성](#novelty-metric) | 사용자가 모를 만한 정도, 목록 내 거리와 다름 |

## 더 읽을거리
- [A Critical Reexamination of Intra-List Distance and Dispersion (arXiv 2305.13801)](https://arxiv.org/html/2305.13801) — ILD·분산도 비교, GILD.
- [Improving Recommendation Lists Through Topic Diversification (Ziegler 외, WWW 2005)](https://files.grouplens.org/papers/ziegler-www05.pdf) — ILS와 주제 다양화(검색으로 확인, 본문 미열람).
