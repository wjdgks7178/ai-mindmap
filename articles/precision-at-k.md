# Precision@k

> 상위 k개 결과 중 **관련 있는 결과의 비율**. P@k = (상위 k의 관련 문서 수) / k.

## 쉽게 말하면
검색 결과 첫 화면 10개 중 쓸 만한 게 4개면 정밀도는 0.4다. 몇 번째에 있는지는 보지 않고 첫 화면의 "쓸모 있는 비율"만 본다.

## 자세히
위키백과 "Evaluation measures (information retrieval)"(열어 확인).
- **정의**: 정밀도는 가져온 문서 중 관련 있는 비율이고, 상위 k개만 보면 P@k = 상위 k의 관련 문서 수 / k. 예: 상위 10개 중 4개 관련 → P@10 = 0.4.
- **장점**: 상위 k개만 사람이 확인하면 되므로 수작업 채점이 쉽다.
- **한계(위키)**: ① 상위 k 안에서 관련 문서의 **위치를 반영하지 않는다**. ② 관련 결과가 k개보다 적은 질의에서는 완벽한 시스템도 1이 될 수 없다.
- **R-precision**: 질의별 관련 문서 수 R을 컷오프로 써서 고정 k 문제를 피한다. R=15개 중 상위 15개에 9개 관련이면 9/15=0.6. P@R이자 R번째 위치의 재현율과 같고 MAP와 상관이 높지만 질의마다 모든 관련 문서를 알아야 한다.
- **다른 지표와의 관계**: [Hit@k](#hit-at-k-metric)는 있나/없나, [nDCG@10](#ndcg-at-10)은 위치·등급을 반영.

## 그림으로 보기
```mermaid
flowchart LR
    T["상위 k개"] --> R["관련 개수 세기"]
    R --> P["P@k = 관련 수 ÷ k"]
```
```mermaid
flowchart TD
    A["P@k: 비율만"] --- B["nDCG: 위치 반영"]
```

## 예시
```python
def precision_at_k(ranked, relevant, k=10):
    return sum(d in relevant for d in ranked[:k]) / k
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| P@k | 상위 k 중 관련 비율 |
| Recall@k | 전체 관련 중 상위 k에 든 비율 |
| R-precision | 질의별 R을 컷오프로 |

## 더 읽을거리
- [Evaluation measures (information retrieval) — Wikipedia](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)) — 정의·한계(열어 확인).
