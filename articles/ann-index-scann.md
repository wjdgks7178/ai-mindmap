# ANN 색인과 ScaNN

> 수천만 개 후보 중 질의 벡터와 가장 가까운 항목을 "약간의 정확도를 양보하고 훨씬 빠르게" 찾는 근사 최근접 이웃(ANN) 색인. ScaNN은 Google이 공개한 대표 구현이다.

## 쉽게 말하면
도서관에서 책 1,000만 권을 하나하나 비교하는 대신, 비슷한 책끼리 구역으로 나눠 놓은 지도를 보고 가까운 구역 몇 군데만 뒤지는 방식이다. 가끔 가장 가까운 한 권을 놓칠 수 있지만 수천 배 빠르다.

## 자세히
(TensorFlow Recommenders 튜토리얼, Google 추천 과정 검색 단계 기준)
- **필요성**: 투 타워 같은 검색 모델에서 후보 임베딩을 모두 점수화하면 후보가 수천만 개일 때 너무 느리다. TFRS의 `BruteForce` 층은 모든 후보와 질의를 비교하므로 **후보가 많은 모델을 서빙하기엔 너무 느리다**고 튜토리얼이 말한다.
- **ANN 색인**: 서빙은 두 구성요소다 — 질의 특징을 질의 임베딩으로 바꾸는 **서빙 질의 모델**과, 질의에 대한 후보를 빠르게 조회하는 **근사 최근접 이웃(ANN) 색인**(서빙 후보 모델). 색인은 오프라인에서 후보 임베딩으로 미리 만든다.
- **ScaNN**: TFRS의 `tfrs.layers.factorized_top_k.ScaNN` 층. 선택적 의존성이며 별도 설치(`pip install scann`)가 필요하다. 튜토리얼은 이 방식이 조회를 약간 덜 정확하게 하는 대신 **큰 후보 집합에서 수 자릿수 빠르다**고 설명하고, **수천만 후보** 집합에서 효율적으로 추천을 낼 수 있다고 한다. 영화 예시에서 `BruteForce`는 사용자 42에게 "Rudy (1993)" 등을, ScaNN은 "Rudy (1993)", "Nell (1994)", "Houseguest (1994)"를 내놔 **결과가 약간 다를 수 있음**을 보여 준다(근사이기 때문).
- **내보내기**: 색인을 포함한 모델을 `SavedModel`로 저장해 TensorFlow Serving으로 서빙할 수 있다.
- **대안**(Google 검색 단계 문서): 질의 임베딩이 고정이라면(연관 항목 추천) 상위 후보를 **오프라인에서 미리 계산**할 수 있고, 아니면 ScaNN 같은 ANN 도구를 쓴다.
- 다른 ANN 구현(예: HNSW 기반 도구)은 이번에 확인하지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
    C["후보 임베딩 수천만 개"] --> I["오프라인: ANN 색인 구축"]
    Q["온라인: 사용자 → 질의 임베딩"] --> L["색인 조회 (근사)"]
    I --> L
    L --> T["상위 K 후보"]
```
```mermaid
flowchart TD
    B["BruteForce: 전부 비교 (정확, 느림)"] -.->|"대체"| S["ScaNN: 구역을 좁혀 근사 (빠름)"]
    S --> R["정확도를 조금 양보"]
```

## 예시
```python
import tensorflow_recommenders as tfrs
scann_index = tfrs.layers.factorized_top_k.ScaNN(model.user_model)
scann_index.index_from_dataset(
    tf.data.Dataset.zip((movies.batch(100), movies.batch(100).map(model.movie_model))))
_, titles = scann_index(tf.constant(["42"]))
```
실서비스에서는 근사 결과와 정확한 결과의 겹치는 비율(재현율@K)을 재서 속도와 정확도 균형을 정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BruteForce | 모든 후보를 비교, 정확하지만 느림 |
| ANN(ScaNN 등) | 근사, 빠름, 소폭 오차 |
| 오프라인 사전 계산 | 질의가 고정일 때 가능 |
| [투 타워 검색](#two-tower-retrieval) | ANN을 서빙에 쓰는 모델 |

## 더 읽을거리
- [TFRS 기본 검색 튜토리얼](https://www.tensorflow.org/recommenders/examples/basic_retrieval) — BruteForce와 ScaNN 서빙.
- [Google: 검색 단계](https://developers.google.com/machine-learning/recommendation/dnn/retrieval) — 최근접 탐색과 확장.
