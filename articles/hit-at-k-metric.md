# Hit@k 지표

> 상위 k개 추천 안에 **정답(관련 항목)이 하나라도 있으면 1, 없으면 0**으로 세어 평균한 지표(적중률). 추천 논문에서 Hit@5·HR@10 등으로 보고된다.

## 쉽게 말하면
추천 10개 안에 사용자가 실제로 고른 영화가 들어 있으면 "맞혔다". 몇 번째인지는 따지지 않고 맞혔는지만 센다.

## 자세히
- **정의(일반적 사용)**: 사용자마다 정답이 하나인 오프라인 평가(예: 마지막 항목 하나 가리기)에서 Hit@k = (정답이 상위 k에 있는 사용자 수) / (전체 사용자 수). 위키백과 "Evaluation measures (information retrieval)"는 Hit Rate를 "기타 지표"로 나열만 하고 정의하지 않아 이 정의는 아래 논문들의 사용례와 일반 관행에 근거한 설명이다.
- **논문 사용례**: InteRecAgent의 사용자 시뮬레이터 평가 Hit@5(Steam 0.87 등, [RecLlama](#reclama-tool-learning)), RecLM의 HR@10(Steam 0.0797 등, [RecLM-cgen](#recllm-cgen-token)), TIGER의 Recall@5(Beauty 0.0454, [TIGER 콜드스타트](#tiger-cold-start)). 정답이 하나인 설정에서는 Recall@k와 Hit@k가 같은 값이 된다(추론).
- **관련 지표(위키)**: Precision@k = 상위 k 중 관련 문서 수 / k(예: 10개 중 4개 → 0.4). 위치를 고려하지 않고, 관련 결과가 k개보다 적은 질의에서는 완벽한 시스템도 1이 안 된다. R-precision은 질의별 관련 문서 수 R을 컷오프로 쓴다.
- **한계(추론)**: 위치를 보지 않는다(1위든 10위든 같음). 순위 품질은 [nDCG@10](#ndcg-at-10)·MRR로 보완한다. 단일 정답 평가는 다른 좋은 항목을 오답으로 처리한다.
- k를 키우면 값이 오르므로 비교는 같은 k에서 한다.

## 그림으로 보기
```mermaid
flowchart LR
    T["사용자의 정답 항목"] --> C{"상위 k에 있나?"}
    R["추천 상위 k"] --> C
    C -->|"예"| H1["Hit = 1"]
    C -->|"아니오"| H0["Hit = 0"]
    H1 --> A["사용자 평균 = Hit@k"]
    H0 --> A
```
```mermaid
flowchart TD
    A2["Hit@k: 있나 없나"] --- B2["nDCG: 위치 반영"] --- C2["MRR: 첫 정답 순위"]
```

## 예시
```python
def hit_at_k(ranked, target, k=10):
    return int(target in ranked[:k])
hits = [hit_at_k(r, t) for r, t in zip(rankings, targets)]
print(sum(hits) / len(hits))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Hit@k | 있나 없나(위치 무시) |
| Precision@k | 상위 k 중 관련 비율 |
| [nDCG@10](#ndcg-at-10) | 등급·위치 반영 |

## 더 읽을거리
- [Evaluation measures (information retrieval) — Wikipedia](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)) — P@k·R-precision(열어 확인).
- [InteRecAgent (arXiv 2308.16505)](https://arxiv.org/abs/2308.16505) — Hit@5 사용례.
