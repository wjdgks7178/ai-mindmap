# precision@k

> **precision@k**는 검색이 돌려준 **상위 k개 결과 중 실제로 관련 있는 것의 비율**이다. recall@k가 "빠뜨림"을 본다면 precision@k는 "잡음(쓸모없는 결과)"을 본다.

## 쉽게 말하면
도서관 사서가 책 10권을 가져왔는데 그중 7권이 내가 찾던 주제의 책이면 precision@10은 0.7이다. 찾던 책이 전부 몇 권인지는 상관하지 않고 "가져온 것이 얼마나 쓸모 있나"만 본다.

## 자세히
(Pinecone "Offline Evaluation" 글을 2026-12-14에 읽었다.)
- **정의(Pinecone)**: Precision@K = (상위 K 중 관련 항목 수) ÷ K. 예: 상위 2개 중 1개가 관련 있으면 Precision@2 = 1/2 = **0.5**.
- **recall@k와의 차이**: 같은 예에서 관련 이미지가 전체 4개이고 상위 2개 안에 1개뿐이면 Recall@2 = 1/4 = 0.25였다. precision의 분모는 **k**, recall의 분모는 **전체 정답 수**다([recall@k](#recall-at-k-definition)).
- **특징(해석)**
  - k가 커지면 대체로 **precision은 내려가고 recall은 올라간다**(거래 관계).
  - **순서는 보지 않는다.** 상위 k 안에서 정답이 1위든 k위든 같다. 순서가 중요하면 MRR·NDCG를 쓴다.
  - 정답이 k개보다 적은 질의는 precision이 1.0에 도달할 수 없다.
- **RAG에서의 쓰임(제안)**: 모델에 넣는 k개 근거 중 관련 없는 것이 많으면 프롬프트가 길어지고 방해 정보가 늘어난다. 최종 전달 단계에서는 precision을, 후보 검색 단계에서는 recall을 중시하는 것이 일반적인 역할 분담이다([재순위화](#reranking-top-150)).
- **측정 방법(제안)**: 질의-정답 라벨이 필요하다. 라벨이 없으면 모델 기반 채점을 쓰되 채점기 자체의 오류를 점검한다.

## 그림으로 보기
```mermaid
flowchart TD
  K["상위 k개 결과"] --> R["그중 관련 있는 수"]
  R --> P["precision@k = 관련 수 ÷ k"]
```
```mermaid
flowchart LR
  K1["k 작게"] --> A["precision↑ recall↓"]
  K2["k 크게"] --> B["precision↓ recall↑"]
```

## 예시
```python
def precision_at_k(retrieved, relevant, k):
    top = retrieved[:k]
    return sum(d in set(relevant) for d in top) / k
```
- 교육 소재: 검색 결과 상위 10개를 사람이 O/X로 표시해 precision@10을 직접 계산해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| precision@k | 상위 k 중 정답 비율(잡음) |
| [recall@k](#recall-at-k-definition) | 전체 정답 중 상위 k에 든 비율(빠뜨림) |
| [MRR](#mrr-metric) | 첫 정답의 순위 |
| 정확도(accuracy) | 분류에서 맞힌 비율. 검색 지표와 다름 |

## 더 읽을거리
- [Offline Evaluation (Pinecone)](https://www.pinecone.io/learn/offline-evaluation/) — precision@K·recall@K 정의와 예(직접 읽음).
