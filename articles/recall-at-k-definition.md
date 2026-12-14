# recall@k 정의

> **recall@k**는 "정답으로 알려진 항목들 중 **상위 k개 결과 안에 들어온 비율**"이다. 근사 검색(ANN)에서는 "정확 검색의 상위 k개 이웃 중 근사 검색이 찾아낸 비율"로 쓰며, 정확도 지표로 가장 흔하다.

## 쉽게 말하면
시험에 나올 중요 문제 4개 중 2개가 내가 정리한 요약집 첫 장(상위 k)에 들어 있다면 recall은 2/4 = 0.5다. 요약집이 얼마나 두꺼운지는 따지지 않고 "빠뜨린 것이 얼마나 되나"를 본다.

## 자세히
(Pinecone "Offline Evaluation" 글과 ANN-Benchmarks README를 2026-12-14에 읽었다.)
- **정의(Pinecone)**: Recall@K = (상위 K에 들어온 관련 항목 수) ÷ (데이터셋 전체의 관련 항목 수). 예: 관련 이미지가 4개이고 그중 1개가 상위 2개에 있으면 Recall@2 = 1/4 = **0.25**.
- **precision@k와 구분(Pinecone)**: Precision@K = (상위 K 중 관련 항목 수) ÷ K. 같은 예에서 Precision@2 = 1/2 = **0.5**. recall은 "빠뜨림", precision은 "잡음"을 본다.
- **ANN에서의 쓰임**: ANN-Benchmarks는 정답 상위 100개 이웃을 가진 데이터셋으로 **재현율과 속도(QPS)의 균형**을 비교한다(README). 이때 "관련 항목"은 **정확 검색(brute force)이 돌려주는 진짜 최근접 이웃**이다.
- **함께 알아 둘 순위 지표(Pinecone)**
  | 지표 | 의미 |
  |---|---|
  | MRR | 첫 관련 결과의 순위 역수의 평균. 예: 순위 2, 1, 5 → (0.5+1.0+0.2)/3 ≈ 0.57 |
  | MAP@K | 관련 결과가 위에, 자주 나올수록 높은 평균 정밀도 |
  | NDCG@K | 등급 있는 관련도를 순위 할인과 함께 평가. 1.0이 완벽 |
- **RAG에서의 해석(제안)**: 검색 단계의 recall@k가 낮으면 정답 근거가 모델에 전달되지 않아 답이 틀린다. 그래서 [재순위화(150→20)](#reranking-top-150) 전의 후보 단계 recall을 따로 측정한다.
- **주의**: k가 커지면 recall은 오르기 쉽지만 프롬프트가 길어진다. k와 recall을 함께 보고한다. 관련 항목의 정답 라벨이 필요하다.

## 그림으로 보기
```mermaid
flowchart TD
  A["정답 항목 4개"] --> B["검색 결과 상위 k개"]
  B --> C["그중 정답 포함 수"]
  C --> D["recall@k = 포함 수 ÷ 4"]
```
```mermaid
flowchart LR
  R["recall: 빠뜨림 점검"] --- P["precision: 잡음 점검"]
```

## 예시
```python
def recall_at_k(retrieved, relevant, k):
    top = set(retrieved[:k])
    return len(top & set(relevant)) / len(relevant)

recall_at_k(["d3","d9","d1"], ["d1","d2","d3","d4"], 2)   # 1/4 = 0.25
```
- 교육 소재: "찾은 것 중 맞는 비율(precision)"과 "맞는 것 중 찾은 비율(recall)"을 구분하는 훈련.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| recall@k | 전체 정답 중 상위 k에 든 비율 |
| precision@k | 상위 k 중 정답 비율 |
| MRR | 첫 정답의 위치 |
| [재현율-QPS 곡선](#recall-qps-curve) | recall을 속도와 함께 보는 곡선 |

## 더 읽을거리
- [Offline Evaluation (Pinecone)](https://www.pinecone.io/learn/offline-evaluation/) — recall@K, precision@K, MRR, MAP, NDCG 정의(직접 읽음).
- [ANN-Benchmarks (GitHub)](https://github.com/erikbern/ann-benchmarks) — ANN에서의 재현율(직접 읽음).
