# MAP(평균 정밀도의 평균)

> 질의마다 **정밀도를 관련 문서가 나타나는 모든 위치에서 평균**한 값(AP)을 구하고, 질의 전체에서 다시 평균한 지표. 관련 문서가 여러 개일 때 순위 전체의 품질을 한 숫자로 나타낸다.

## 쉽게 말하면
관련 문서가 나올 때마다 "여기까지 몇 퍼센트가 쓸모 있었나"를 적어 평균 낸다. 관련 문서가 위쪽에 몰려 있을수록 평균이 높아진다.

## 자세히
위키백과 "Evaluation measures (information retrieval)"(열어 확인).
- **AP 이산 공식**: AveP = Σ_{k=1}^{n} P(k)·rel(k) / (전체 관련 문서 수). P(k)는 순위 k에서의 정밀도, rel(k)는 k번째가 관련 있으면 1. 관련 문서이지만 검색되지 않은 것은 정밀도 0으로 센다.
- **의미**: 정밀도-재현율 곡선 아래 면적. 일부 구현은 곡선의 "굴곡"을 줄이려 보간한다(예: PASCAL VOC는 재현율 {0, 0.1, …, 1.0}에서 보간 정밀도를 평균).
- **MAP**: 질의별 AP의 평균 = Σ AveP(q) / Q.
- **직접 계산한 예**: 순위 [관련, 비관련, 관련, 비관련, 비관련, 관련], 관련 문서 총 3개. P(1)=1, P(3)=2/3, P(6)=3/6 → AP = (1 + 0.667 + 0.5)/3 ≈ 0.722(파이썬으로 검산). 위키 문서에는 숫자 예시가 없어 이 값은 이 노드의 계산이다.
- **MRR과의 차이**: MRR은 첫 관련 항목만 보지만 MAP는 모든 관련 항목을 반영한다([MRR](#mrr-metric)). 관련 문서가 여러 개일 때 MAP를 권한다는 위키의 서술과도 맞는다.
- 한계(추론): 이진 관련도 가정이라 등급 관련도는 [nDCG](#ndcg-at-10)가 더 적합.

## 그림으로 보기
```mermaid
flowchart LR
    R["순위 목록"] --> P["관련 문서가 나온 위치마다 P(k)"]
    P --> A["AP = 합 ÷ 전체 관련 수"]
    A --> M["MAP = 질의별 AP의 평균"]
```
```mermaid
flowchart TD
    A1["관련 문서가 위쪽"] --> A2["AP 큼"]
    B1["관련 문서가 아래쪽·미검색"] --> B2["AP 작음"]
```

## 예시
```python
def average_precision(rels, total_relevant):
    hits, s = 0, 0.0
    for k, r in enumerate(rels, 1):
        if r:
            hits += 1; s += hits / k
    return s / total_relevant
print(average_precision([1,0,1,0,0,1], 3))   # ≈ 0.722
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MAP | 모든 관련 문서 위치의 정밀도 평균 |
| [MRR](#mrr-metric) | 첫 관련 문서만 |
| [Precision@k](#precision-at-k) | 한 컷오프의 비율 |

## 더 읽을거리
- [Evaluation measures (information retrieval) — Wikipedia](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)) — AP·MAP(열어 확인).
