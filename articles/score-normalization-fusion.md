# 점수 정규화 결합

> 검색기마다 점수 범위가 달라 그대로 더할 수 없으므로, 각 점수를 **같은 눈금(예: 0~1)** 으로 맞춘 뒤 **가중합**으로 합치는 방식. [RRF](#rrf)가 순위만 쓰는 것과 달리 점수 차이까지 반영한다.

## 쉽게 말하면
국어는 100점 만점, 영어는 10점 만점인 시험 점수를 그냥 더하면 국어가 결과를 지배한다. 둘 다 100점 만점으로 환산(정규화)한 뒤, 중요한 과목에 가중치를 주어 더하는 방식이다.

## 자세히
- **점수 눈금이 다른 이유(Microsoft Learn, 2026-11 갱신)**: 전문 검색 BM25는 상한이 없고, 벡터 검색(코사인)은 대략 0~1 범위다. 알고리즘마다 점수의 범위·크기가 다르다.
- **min-max 정규화**: `(score − min) / (max − min)`로 각 검색의 점수를 0~1로 환산(Elastic 블로그). 1위는 1.0이 된다. 약점: 1위가 사실 약한 결과여도 1.0이 되어 절대 크기 정보는 사라진다(Elastic 글의 추론 부분을 정리).
- **가중합**: `최종점수 = w1·정규화_벡터 + w2·정규화_BM25`. Elastic의 linear retriever 예시는 `5 * knn + 1.5 * bm25`. 정규화 없이 가중치를 주면 큰 점수의 BM25가 가중치와 무관하게 지배할 수 있다.
- **RRF와 비교**: RRF는 `1/(rank+k)`(보통 k=60)의 순위 기반이라 튜닝이 필요 없지만 "얼마나 더 좋은가"를 못 본다. Elastic의 예: BM25 점수 100 대 1.5인 두 문서에서 RRF는 순위만 보고 뒤집힌 결과를 낼 수 있다. 정규화 가중합은 점수 차이를 살리고 가중치로 조절할 수 있으나 튜닝 비용이 든다.
- **선택 기준**: 튜닝 데이터가 없으면 RRF로 시작, 평가 세트가 생기면 가중합을 시도 → [결합 방식 평가](#fusion-evaluation).
- Azure AI Search는 벡터 쿼리에 weight 배율(예: 0.5, 2.0)을 줄 수 있고, 하이브리드 병합은 RRF를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    A["BM25 점수<br/>상한 없음"] --> N1["min-max 0~1"]
    B["벡터 점수<br/>약 0~1"] --> N2["min-max 0~1"]
    N1 --> W["가중합 w1·a + w2·b"]
    N2 --> W
    W --> R["최종 순위"]
```
```mermaid
flowchart TD
    Q{"튜닝용 평가 세트가 있나?"} -->|"없음"| RRF["RRF로 시작"]
    Q -->|"있음"| L["정규화 + 가중합 시도"]
    L --> E["평가로 RRF와 비교"]
```

## 예시
- Elasticsearch linear retriever: 각 하위 retriever에 `"normalizer": "minmax"`와 `weight`를 지정.
- 사내 문서 검색: 고유명사 위주 질의는 BM25 가중을 높이고, 자연어 질의는 벡터 가중을 높이도록 실험.
- 교육 포인트: "서로 다른 단위의 점수는 환산 없이 더하지 않는다."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [RRF](#rrf) | 순위만 사용, 튜닝 불필요 |
| 정규화 가중합 | 점수 크기 반영, 가중치 튜닝 필요 |
| [하이브리드 검색](#hybrid-search) | 두 방식을 함께 쓰는 구성 전체 |
| [리랭킹](#reranking) | 합친 뒤 더 정교한 모델로 재정렬 |

## 더 읽을거리
- [Elastic: linear retriever로 하이브리드 검색](https://www.elastic.co/search-labs/blog/linear-retriever-hybrid-search) — minmax·가중합·RRF 비교(직접 읽음).
- [Microsoft Learn: Hybrid search scoring (RRF)](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) — 점수 범위 표와 가중치(직접 읽음).
