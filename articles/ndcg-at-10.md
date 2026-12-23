# nDCG@10

> 순위 목록 **상위 10개**의 품질을 0~1로 재는 지표. 관련도가 높은 항목이 위에 있을수록 높고(위치 할인), 이상적인 순서의 점수로 나눠 질의 간 비교가 가능하다.

## 쉽게 말하면
시험에서 중요한 문제를 앞에 배치할수록 높은 점수를 주고, 최선의 배치를 했을 때 점수 대비 얼마나 되는지를 백분율로 매기는 것이다.

## 자세히
위키백과 "Discounted cumulative gain"(열어 확인).
- **DCG**: 방식 1 DCG_p = Σ rel_i / log₂(i+1), 방식 2 DCG_p = Σ (2^rel_i − 1) / log₂(i+1)(관련 문서 강조, 산업·Kaggle에서 흔함). 이진 관련도에서는 둘이 같고, 방식 1에서는 로그의 밑이 nDCG에 영향이 없다.
- **IDCG**: 위치 p까지의 최대 가능 DCG(관련도 높은 순 정렬). **nDCG_p = DCG_p / IDCG_p**, 완벽한 순위는 1.0.
- **위키 예시(관련도 3,2,3,0,1,2)**: CG₆=11, DCG₆≈6.861, 이상 순서 3,3,3,2,2,2의 IDCG₆≈8.740 → nDCG₆≈0.785(파이썬으로 검산해 같은 값). D3와 D4를 바꾸면 CG는 같지만 DCG는 낮아진다.
- **@10**: p=10, 상위 10개만 평가. 검색·추천에서 가장 흔한 컷오프.
- **한계(위키)**: 나쁜 문서가 벌점을 받지 않음, 빠진 문서가 벌점을 받지 않음, 동일하게 좋은 결과를 다루기 어려움(nDCG@1은 첫 결과만 봄), 부분 관련도 정보만 있으면 이상 순서를 알기 어려움.
- 이 지도의 다른 노드에서 RankGPT·PRP·RankZephyr 비교 등에서 nDCG@10이 널리 쓰인다.

## 그림으로 보기
```mermaid
flowchart LR
    R["관련도 순서"] --> D["위치 할인 후 합 = DCG"]
    I["이상 순서"] --> ID["IDCG"]
    D --> N["nDCG = DCG ÷ IDCG"]
    ID --> N
```
```mermaid
flowchart TD
    A["위쪽 관련 문서"] --> A1["할인 작음 → 점수 큼"]
    B["아래쪽 관련 문서"] --> B1["할인 큼 → 점수 작음"]
```

## 예시
```python
import math
rel = [3,2,3,0,1,2]
dcg = sum(r/math.log2(i+2) for i, r in enumerate(rel))      # 6.861
idcg = sum(r/math.log2(i+2) for i, r in enumerate([3,3,3,2,2,2]))  # 8.740
print(dcg/idcg)                                              # 0.785
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| nDCG@10 | 등급 관련도·위치 할인 |
| MRR | 첫 관련 항목의 순위만 |
| Hit@k | 상위 k에 정답이 있는지 |

## 더 읽을거리
- [Discounted cumulative gain — Wikipedia](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) — 정의·예·한계(열어 확인).
