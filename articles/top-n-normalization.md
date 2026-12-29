# 상위 N개 내 정규화

> 점수 정규화(min-max 등)를 **전체 문서가 아니라 각 검색기가 돌려준 상위 N개 결과 안에서만** 계산하는 방식. 실제 검색 엔진은 질의별로 돌려받은 결과만 가지고 최솟값·최댓값을 구하므로 N의 크기가 정규화 결과를 좌우한다.

## 쉽게 말하면
시험 석차를 "전교 1,000명" 기준으로 할지 "우리 반 상위 30명" 기준으로 할지에 따라 같은 점수가 다르게 환산된다. 검색에서도 후보 몇 개를 가져왔느냐에 따라 "이 점수는 최고점의 몇 %"가 달라진다.

## 자세히
(확인: OpenSearch 블로그 "An overview of rank normalization in hybrid search"와 Mixpeek 가이드 직접 읽음, Bruch 외(arXiv 2210.11934) 4절 직접 읽음. 2026-12.)
- **질의별·하위 질의별 독립 계산(OpenSearch)**: 정규화는 하위 질의(예: 키워드 match, 신경망 neural)마다 따로 돌며, min·max는 **그 하위 질의가 돌려준 문서들**에서 구한다. 따라서 결과 척도는 색인 전체가 아니라 반환된 집합 기준이다. 문서가 명시적으로 "상위 N 설정"이라고 말하지는 않는다.
- **논문의 정의**: Bruch 외는 한 질의의 후보 합집합 U_k(q)(각 검색기가 낸 상위 k개의 합) 위에서 최솟값·최댓값을 정의한다. 실험에서는 BM25와 벡터 검색 각각 상위 1,000개를 후보로 쓴다.
- **N이 작거나 크면(해석)**: N이 작으면 최솟값이 높게 잡혀 점수가 더 넓게 퍼지고, 하위 결과를 일부러 자른 효과가 생긴다. N이 크면 꼬리 점수가 최솟값을 끌어내려 상위 점수들이 압축된다.
- **min-max의 문제(Mixpeek)**: 한 목록의 최상위가 항상 1.0, 최하위가 0.0이 되어 그 목록에 쓸 만한 신호가 없을 때도 가짜 확신을 만든다. 이상치 하나(예: BM25 24.5)가 모든 값을 0 쪽으로 밀어낸다.
- **OpenSearch의 처리**: 같은 점수·결과 1개일 때 고정값(SINGLE_RESULT_SCORE), 정확히 0.0이 되는 점수는 MIN_SCORE(0.001)로 바꾼다(0.0은 match_none 의미라서). 이상치 영향이 크면 L2 정규화를 선택지로 든다(해석 비용 증가).
- **한쪽에만 나온 문서(검색 요약)**: 한 검색기 목록에만 나온 문서는 다른 쪽 정규화 점수를 0으로 두는 구현이 있다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질의"] --> B["BM25 상위 N"]
  Q --> V["벡터 상위 N"]
  B --> NB["이 N개 안에서 min-max"]
  V --> NV["이 N개 안에서 min-max"]
  NB --> C["가중합 결합"]
  NV --> C
```
```mermaid
flowchart TD
  S["N 작음"] --> S1["점수 넓게 퍼짐, 꼬리 영향 적음"]
  L["N 큼"] --> L1["꼬리가 최솟값을 낮춰 상위 점수 압축"]
  O["이상치 하나"] --> O1["max가 커져 나머지가 0 근처"]
```

## 예시
BM25 상위 100개 중 1등이 24.5점이고 나머지가 6~9점대라면 min-max 후 1등만 1.0이고 나머지는 0.3 이하로 눌린다. 같은 목록을 상위 20개로 줄여 정규화해도 1등이 여전히 지배한다. 이상치를 자르거나(클리핑) z-점수를 쓰는 이유다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 상위 N 내 정규화 | 반환된 결과 안에서 최소·최대 계산 |
| 전체 코퍼스 기준 정규화 | 불가능하거나 비현실적(전체 점수 계산 필요) |
| [z-점수 결합](#z-score-fusion) | 평균·표준편차 기반, 이상치에 덜 민감 |
| [점수 클리핑](#score-clipping) | 상·하한으로 이상치를 자름 |
| [점수 범위 불일치](#score-range-mismatch) | 정규화가 필요한 이유 |

## 더 읽을거리
- [An overview of rank normalization in hybrid search — OpenSearch](https://opensearch.org/blog/how-does-the-rank-normalization-work-in-hybrid-search/) — 하위 질의별 min-max·L2 정규화(직접 읽음).
- [Hybrid Search Fusion — Mixpeek](https://mixpeek.com/guides/hybrid-search-fusion-rrf-score-normalization) — 이상치와 z-점수 설명(직접 읽음, 벤더 가이드).
- [An Analysis of Fusion Functions for Hybrid Retrieval](https://arxiv.org/pdf/2210.11934) — 후보 합집합 위의 정규화 정의(직접 읽음).
