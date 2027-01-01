# 주제 이상치 처리

> 주제 모델링(BERTopic)에서 HDBSCAN이 **어느 주제에도 넣지 못한 문서(주제 -1)** 를 다루는 방법. 버리지 않고 **가장 가까운 주제로 재배정**하거나, 별도 '기타' 범주로 모아 분석한다. BERTopic은 `reduce_outliers`로 네 가지 전략을 제공한다.

## 쉽게 말하면
분류 작업에서 **"어디에도 안 맞는 서류"** 가 한 상자 쌓인다. 버리면 정보가 사라지고, 아무 폴더에나 넣으면 폴더가 오염된다. 그래서 (1) 정말 비슷한 폴더가 있으면 옮기고 (2) 아니면 '기타' 상자에 모아 나중에 다시 살펴본다.

## 자세히
(BERTopic 공식 문서의 Outlier reduction 페이지와 HDBSCAN 문서를 직접 읽고 정리. 2027-01-01.)
- **왜 생기나**: HDBSCAN·DBSCAN·OPTICS는 밀도가 낮은 점을 **노이즈(-1)** 로 둔다. 문서 수가 많을수록, `min_cluster_size`가 클수록 -1 비율이 커진다([HDBSCAN](#hdbscan)).
- **`reduce_outliers(docs, topics)`의 전략**(기존 주제로만 재배정; 주제 자체를 새로 만들지는 않음):
  1. **c-TF-IDF(기본)**: 이상치의 c-TF-IDF 표현과 각 주제 표현의 **코사인 유사도** 비교. 빠르다.
  2. **probabilities**: HDBSCAN의 소프트 클러스터링 확률 사용. 모델 생성 시 `calculate_probabilities=True` 필요.
  3. **distributions**: `.approximate_distribution`으로 문서의 주제 분포를 구해 가장 우세한 주제로 배정. 보통 느리다.
  4. **embeddings**: 이상치 문서 임베딩과 주제 임베딩의 코사인 유사도. 사전 계산한 임베딩을 넘기면 빨라진다.
- **`threshold`**: 이상치를 주제에 붙이기 위한 **최소 유사도·거리 기준**. 높이면 재배정이 줄고, 낮추면 공격적으로 붙인다.
- **운영 순서(문서 권장)**: 빠른 전략(c-TF-IDF + 임계값)을 먼저, 남은 것에 느린 전략(distributions)을 적용. `reduce_outliers`는 내부 주제를 갱신하지 않으므로 전략을 **체이닝**해도 된다.
- **주의**: 이상치는 주제 표현을 만들 때 **무시**되었으므로 재배정 후 `.update_topics(docs, topics=new_topics)`로 표현·빈도를 갱신할지 정한다. 이후 주제 축소·병합과 같이 쓰면 **오류가 날 수 있다**고 문서가 경고한다.
- **분석 관점(해석)**: 이상치는 오류가 아니라 **새 주제의 싹이거나 잡음**일 수 있다. 일정 비율(예: 5~15%)을 넘으면 파라미터를, 비율이 낮아도 내용이 다양하면 '기타 범주 승격' 같은 후속 처리를 검토한다([기타 범주 승격](#other-category-promotion)).

## 그림으로 보기
```mermaid
flowchart TD
  H["HDBSCAN 결과"] --> O["주제 -1 (이상치)"]
  O --> S{"재배정 전략"}
  S --> A["c-TF-IDF 유사도"]
  S --> B["확률"]
  S --> C["분포"]
  S --> D["임베딩 유사도"]
  A --> T{"threshold 이상?"}
  B --> T
  C --> T
  D --> T
  T -->|"예"| R["가까운 주제로 재배정"]
  T -->|"아니오"| K["-1 유지 → 기타 범주"]
```
```mermaid
flowchart LR
  F["빠른 전략 먼저"] --> G["남은 이상치에 느린 전략"] --> U["update_topics로 표현 갱신"]
```

## 예시
- 리뷰 1만 건에서 이상치 18%: c-TF-IDF(임계값 0.1)로 9%가 재배정, 남은 9%에 embeddings 전략을 추가 적용 후 나머지는 '기타'로 분류.
- 교육: 같은 코퍼스에서 임계값을 바꿔 재배정 수와 주제 품질(대표 단어)의 변화를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 주제 이상치 처리 | -1 문서를 재배정·분리 |
| [HDBSCAN](#hdbscan) | 이상치를 만드는 군집 단계 |
| [기타 범주 승격](#other-category-promotion) | 남은 이상치를 새 범주로 만듦 |
| [c-TF-IDF](#c-tf-idf) | 재배정 전략 중 하나의 기반 |

## 더 읽을거리
- [BERTopic — Outlier reduction](https://maartengr.github.io/BERTopic/getting_started/outlier_reduction/outlier_reduction.html) — 전략·임계값·주의(직접 읽음).
- [How HDBSCAN Works](https://hdbscan.readthedocs.io/en/latest/how_hdbscan_works.html) — 노이즈 정의(직접 읽음).
