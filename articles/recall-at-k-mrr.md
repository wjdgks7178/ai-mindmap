# Recall@k와 MRR

> 검색 순위를 평가하는 두 기본 지표다. **Recall@k**는 "정답 문서 중 상위 k개 안에 들어온 비율", **MRR**은 "첫 정답이 몇 위에 나왔는지의 역수 평균"이다. 하나는 놓친 정답을 세고, 하나는 첫 정답이 얼마나 위에 있는지를 본다.

## 쉽게 말하면
도서관 사서에게 "단 과자 책 찾아 줘"라고 했다. 정답 책이 3권인데 사서가 가져온 상위 4권 안에 2권이 있으면 Recall@4는 2/3이다. 첫 번째로 가져온 책이 정답이면 만점(1), 두 번째에서야 정답이 나오면 절반(0.5)을 주고 질문들의 평균을 내는 것이 MRR이다.

## 자세히
Weaviate의 "Retrieval Evaluation Metrics" 글(직접 읽음)의 정의와 예를 정리했다. 모든 지표는 상위 K개 결과에 대해 0~1이며 클수록 좋다.
- **Recall@K** = (상위 K개 안의 정답 수) ÷ (데이터셋 전체의 정답 수)
  - 예: 질의 "sweet pastry"의 정답은 donut, muffin, scone(3개). 상위 4개 결과가 donut, bagel, muffin, croissant이면 정답 2개 → **Recall@4 = 2/3 ≈ 0.667**.
  - 쓸 때: **정답을 놓치는 비용이 클 때**(RAG에서 근거를 모두 가져와야 할 때).
  - 한계: 전체 정답 수를 알아야 하고, 순위를 보지 않는다(정답이 1위든 K위든 같다).
- **MRR@K** = (1/U) Σ RR_u, RR = 1 ÷ (첫 정답의 순위), U는 질의 수
  - 예: 첫 질의는 donut이 1위라 RR=1. 두 번째 질의는 pretzel(오답), bagel(정답)이라 첫 정답이 2위, RR=0.5 → **MRR = (1+0.5)/2 = 0.75**.
  - 쓸 때: **사용자가 좋은 답 하나를 빨리 얻으면 되는 경우**(질의응답, 최상위 결과 중심).
  - 한계: **첫 정답만** 본다. 이후 목록은 무시한다.
- **같이 읽는 지표**: Precision@K(상위 K 중 정답 비율: 같은 예에서 2/4 = 0.5), MAP(정답을 위쪽에 많이 놓았는가), NDCG(등급 있는 관련성과 순위 반영). 글은 MAP가 MTEB의 Reranking 범주, NDCG가 Retrieval 범주의 기본 지표라고 밝힌다.
- **선택 지침(제안)**
  - RAG에서 필요한 근거 청크를 빠짐없이 가져와야 하면 **Recall@k**(k는 LLM에 실제로 넣는 청크 수와 맞춘다).
  - 첫 결과의 질이 중요한 검색창이면 **MRR**.
  - 둘 다 이진 라벨을 가정한다. 관련성에 등급이 있으면 NDCG가 적합하다.
  - 지표는 항상 **골든 질의 세트**의 같은 질의·정답으로 비교한다([골든 질의 세트](#golden-query-set)).
- **주의**: `pytrec_eval`은 MRR을 구현하지 않는다고 글이 밝힌다. 구현체마다 정의(분모, 컷오프)가 다를 수 있으므로 공식을 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  R["검색 결과 순위"] --> RK["Recall@k: 정답이 상위 k에 몇 개 들어왔나"]
  R --> RR["MRR: 첫 정답의 순위 역수 평균"]
```
```mermaid
flowchart TD
  Q1["질의 1: 첫 정답 1위 → RR=1"] --> M["MRR = 0.75"]
  Q2["질의 2: 첫 정답 2위 → RR=0.5"] --> M
```

## 예시
```python
def recall_at_k(ranked, relevant, k):
    return len(set(ranked[:k]) & set(relevant)) / len(relevant)

def reciprocal_rank(ranked, relevant):
    for i, doc in enumerate(ranked, 1):
        if doc in relevant:
            return 1 / i
    return 0.0

# 질의: sweet pastry → 정답 {donut, muffin, scone}
print(recall_at_k(["donut","bagel","muffin","croissant"], ["donut","muffin","scone"], 4))  # 0.667
```
- 교육 활용: 순위 목록 3개에서 Recall@3와 RR을 손계산하고, 첫 정답이 1위일 때와 3위일 때 값이 어떻게 달라지는지 비교.

## 헷갈리는 것과 비교
| 지표 | 보는 것 | 순위 반영 |
|---|---|---|
| Recall@k | 정답을 얼마나 가져왔나 | 아니오 |
| Precision@k | 가져온 것 중 정답 비율 | 아니오 |
| MRR | 첫 정답의 위치 | 예(첫 정답만) |
| MAP | 정답 전체의 위치 | 예 |
| NDCG | 등급 있는 관련성 + 위치 | 예 |

## 더 읽을거리
- [Retrieval Evaluation Metrics (Weaviate)](https://weaviate.io/blog/retrieval-evaluation-metrics) — 정의와 계산 예(직접 읽음).
