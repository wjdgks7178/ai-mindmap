# HDBSCAN

> **Hierarchical DBSCAN**. 밀도를 기준으로 군집을 찾는 알고리즘. 군집 모양이 제각각이어도 되고, **군집 수를 미리 정하지 않으며**, 어느 군집에도 속하지 않는 점은 **노이즈(-1)** 로 남긴다. BERTopic이 주제 군집을 만들 때 기본으로 쓴다.

## 쉽게 말하면
밤하늘 별 사진에서 "별이 빽빽한 무리"를 찾는 것과 같다. 무리의 모양이 동그랗든 길쭉하든 상관없고, 외톨이 별은 무리에 억지로 끼우지 않는다. K-means처럼 "무리는 5개"라고 미리 정해 줄 필요도 없다.

## 자세히
(HDBSCAN 공식 문서 「How HDBSCAN Works」와 BERTopic 알고리즘 문서를 직접 읽고 정리. 2027-01-01.)
- **1 공간 변환(상호 도달 거리)**: 각 점의 **core distance**는 k번째 이웃까지의 거리. 두 점의 상호 도달 거리는 (두 core distance, 실제 거리) 중 최댓값이다. 희박한 점은 더 멀어지고 밀집 영역은 그대로여서 노이즈에 덜 흔들린다.
- **2 최소 신장 트리(MST)**: 모든 점을 상호 도달 거리 간선으로 잇고 총 가중치가 최소인 트리를 만든다(Prim 등).
- **3 계층 만들기**: 간선을 짧은 순으로 정렬해 군집을 하나씩 합치는 덴드로그램(강건한 단일 연결과 동등).
- **4 트리 압축(min_cluster_size)**: 분할로 생긴 조각이 `min_cluster_size`보다 작으면 **진짜 분할이 아니라 부모에서 떨어져 나간 점**으로 본다. 양쪽이 모두 최소 크기 이상일 때만 분할로 인정해 훨씬 작은 트리가 된다.
- **5 안정적인 군집 선택**: λ = 1/거리. 군집의 **안정도** = 각 점의 (λ_p − λ_birth) 합. 잎 군집에서 시작해 위로 올라가며 부모 안정도가 자식들 합보다 크면 부모를, 아니면 자식들을 택한다. 선택된 군집끼리 조상-자손이 될 수 없다.
- **출력**: 선택된 군집의 점은 정수 라벨, 어느 군집에도 없는 점은 **-1(노이즈)**, `probabilities_`는 군집 소속 강도.
- **BERTopic 기본값(문서 예)**: `min_cluster_size=15`, `metric='euclidean'`, `cluster_selection_method='eom'`, `prediction_data=True`. **UMAP으로 5차원까지 줄인 임베딩**에 적용한다.
- **운영 팁(일반 원칙)**: `min_cluster_size`를 키우면 주제 수가 줄고 노이즈가 늘어난다. 노이즈 문서는 버리지 말고 [주제 이상치 처리](#topic-outlier-handling)로 다룬다.

## 그림으로 보기
```mermaid
flowchart TD
  P["점들"] --> M["상호 도달 거리<br/>희박한 점을 밀어냄"]
  M --> T["최소 신장 트리"]
  T --> H["계층(덴드로그램)"]
  H --> C["min_cluster_size로 압축"]
  C --> S["안정도 기준 선택"]
  S --> L["군집 라벨 + 노이즈 -1"]
```
```mermaid
flowchart LR
  A["K-means: 수 지정·동그란 군집"] -.->|"대비"| B["HDBSCAN: 수 자동·모양 자유·노이즈 허용"]
```

## 예시
- 고객 리뷰 1만 건: UMAP 후 HDBSCAN(min_cluster_size=15)으로 주제 40개와 노이즈 12%가 나왔다면, 노이즈를 재배정하거나 기타 범주로 모아 별도 분석한다.
- 교육: 점 몇 개를 그려 놓고 "밀도 기준으로 군집이 몇 개인가"를 수강생이 직접 묶어 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HDBSCAN | 밀도 계층 기반, 군집 수 자동, 노이즈 허용 |
| K-means | 군집 수 지정, 모든 점을 배정 |
| DBSCAN | 단일 밀도 기준(거리 ε)을 고정 |
| [UMAP](#umap) | 군집 전에 차원을 줄임 |
| [c-TF-IDF](#c-tf-idf) | 군집 후 대표 단어 계산 |

## 더 읽을거리
- [How HDBSCAN Works (공식 문서)](https://hdbscan.readthedocs.io/en/latest/how_hdbscan_works.html) — 5단계 설명(직접 읽음).
- [BERTopic — The Algorithm](https://maartengr.github.io/BERTopic/algorithm/algorithm.html) — 기본 파라미터(직접 읽음).
