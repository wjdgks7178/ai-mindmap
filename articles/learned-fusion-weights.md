# 학습된 결합 가중치

> 여러 검색·추천 결과를 합칠 때 쓰는 가중치(예: 키워드 대 벡터 비율 α)를 감으로 정하지 않고, 정답 라벨이 있는 소량의 데이터로 맞추는 방법.

## 쉽게 말하면
반 대표를 뽑을 때 "필기 점수 50% + 면접 점수 50%"로 시작했다고 하자. 지난해 대표 중 실제로 일을 잘한 사람들의 기록을 보니 면접 점수가 더 잘 맞았다면 비율을 30:70으로 고친다. 결합 가중치도 지난 데이터에 비춰 맞추는 것이다.

## 자세히
(확인: Bruch 외 arXiv 2210.11934 초록, Weaviate 블로그 "Hybrid search fusion algorithms"를 직접 읽음. 본문 실험표는 못 읽었다.)
- **볼록 결합(convex combination, CC)**: `α × 정규화된 키워드 점수 + (1−α) × 정규화된 벡터 점수`처럼 모수 하나로 결합한다. Weaviate의 `relativeScoreFusion`이 이 계열이고 α 기본 예시는 0.5(두 검색을 동등하게)다.
- **논문 결과(초록)**: RRF는 모수에 민감하고, CC가 도메인 안·밖 모두에서 RRF보다 낫다. 학습된 CC는 어떤 점수 정규화를 쓰느냐에 크게 좌우되지 않고, 목표 도메인에서 **소량의 학습 예시만으로 모수 하나를 튜닝**할 수 있다.
- **상용 엔진의 선택(Weaviate)**: `relativeScoreFusion`(min-max 정규화 후 합산)이 1.20에 추가되어 1.24부터 기본값, 이전 기본은 `rankedFusion`(1/(rank+60) 합산)이었다. 내부 벤치마크(FIQA)에서 재현율이 약 6% 올랐다고 하나, 한 데이터셋·내부 벤치마크 결과다(주장). rankedFusion은 오래 기본이었던 이유가 신뢰성이다.
- **튜닝 절차(일반 실무)**:
  1. 질의와 정답 문서 쌍을 수십~수백 개 모은다.
  2. α를 0, 0.1, …, 1로 바꿔 가며 Recall@K·NDCG를 잰다.
  3. 도메인별로 다르면 도메인마다 α를 따로 두고, 질의 유형별로 바꿀 수도 있다.
  4. 데이터가 더 쌓이면 질의별로 가중치를 예측하는 모델(학습 순위 모델)로 넘어간다.
- **주의**: 정규화 방식과 이상치([점수 정규화와 이상치](#score-normalization-outlier))가 결과를 바꿀 수 있다. 지표는 `Recall@K`([후보 단계 재현율](#recall-at-k-candidates))처럼 목적에 맞게 고른다.

## 그림으로 보기
```mermaid
flowchart LR
  D["질의 + 정답 문서<br/>소량의 라벨"] --> T["α 탐색<br/>0 ~ 1"]
  T --> E["Recall@K·NDCG 측정"]
  E --> B["가장 좋은 α 선택"]
  B --> S["서비스 결합식"]
```
```mermaid
flowchart TD
  A["고정 가중치 0.5"] --> B["도메인별 α 튜닝"] --> C["질의별 가중치 모델"]
```

## 예시
- 사내 문서 검색에서 α를 0.3~0.8로 바꿔 가며 정답 문서 재현율이 최대인 값을 찾는다.
- 가상 사례: 상품 검색은 모델명 질의가 많아 키워드 비중이 큰 α가 좋고, 설명형 질의가 많은 FAQ는 벡터 비중이 큰 α가 좋다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 고정 가중치 | 감·기본값으로 정함 |
| 학습된 가중치 | 라벨 데이터로 맞춤 |
| [RRF](#rrf) | 순위 기반, 튜닝 모수 거의 없음(k) |
| [순위 결합 vs 점수 결합](#rank-fusion-vs-score-fusion) | 어떤 결합 방식을 쓸지의 상위 선택 |

## 더 읽을거리
- [An Analysis of Fusion Functions for Hybrid Retrieval (arXiv 2210.11934)](https://arxiv.org/abs/2210.11934) — CC vs RRF(초록 읽음).
- [Hybrid search fusion algorithms (Weaviate)](https://weaviate.io/blog/hybrid-search-fusion-algorithms) — rankedFusion과 relativeScoreFusion(직접 읽음).
