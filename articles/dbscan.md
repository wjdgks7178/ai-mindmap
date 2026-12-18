# DBSCAN

> **밀도가 높은 곳을 군집으로, 외딴 점을 잡음(noise)으로** 보는 군집화 알고리즘. K를 미리 정할 필요가 없고 군집이 **어떤 모양이든** 찾을 수 있으며 이상치를 `-1` 라벨로 분리해 준다. 핵심 설정은 반경 `eps`와 최소 이웃 수 `min_samples`다.

## 쉽게 말하면
**밤 하늘의 별자리**를 찾는 방식이다. 별이 빽빽이 모인 곳은 하나의 별무리이고, 홀로 떨어진 별은 어느 무리에도 속하지 않는다. 몇 개의 무리가 있을지 미리 말하지 않아도 빽빽한 정도만 보고 무리를 나눈다.

## 자세히
(scikit-learn *Clustering* 문서 DBSCAN 절, 직접 읽음)
- **용어**
  - **핵심 표본(core sample)**: 거리 `eps` 안에 다른 표본이 `min_samples`개 이상 있는 점.
  - **군집**: `eps` 이웃 관계로 서로 이어진 핵심 표본들의 집합 + 그 근처의 비핵심 표본(경계점).
  - **잡음(outlier)**: 핵심도 아니고 모든 핵심 표본에서 `eps` 이상 떨어진 점. 라벨 `-1`.
- **매개변수**: `min_samples`가 클수록, `eps`가 작을수록 군집을 이루는 데 **더 높은 밀도**가 필요하다. `eps`는 기본값으로 두기 어렵고 중요하다 — **너무 작으면 대부분이 잡음**, **너무 크면 군집이 합쳐진다**.
- **장점**: 임의 모양 군집, 잡음을 자동으로 분리, K 불필요. **한계**(해석): 밀도가 서로 다른 군집이 섞이면 하나의 `eps`로 처리하기 어렵고, 고차원에서는 거리 개념이 약해져 `eps` 고르기가 어렵다([차원의 저주](#curse-of-dimensionality)).
- **K-means와의 선택**: 둥글고 크기가 비슷한 무리 + K를 아는 경우는 [K-means](#k-means), 구불구불한 모양이나 이상치 탐지가 필요하면 DBSCAN.

## 그림으로 보기
```mermaid
flowchart TD
    P["점 하나 선택"] --> Q{"eps 안 이웃 수 ≥ min_samples?"}
    Q -- 예 --> C["핵심 표본: 군집 확장<br/>이웃의 이웃도 포함"]
    Q -- 아니오 --> R{"핵심 표본의 eps 안에 있나?"}
    R -- 예 --> B["경계점: 군집에 편입"]
    R -- 아니오 --> N["잡음 라벨 -1"]
```
```mermaid
flowchart LR
    D["지도의 점 데이터"] --> DB["DBSCAN eps·min_samples"]
    DB --> G["밀집 지역 = 군집들"]
    DB --> O["외딴 점 = 잡음"]
```

## 예시
```python
from sklearn.cluster import DBSCAN
db = DBSCAN(eps=0.5, min_samples=5).fit(X)
labels = db.labels_          # -1 은 잡음
n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
print(n_clusters, "개 군집,", (labels == -1).sum(), "개 잡음")
```
카드 거래 데이터에서 일반 거래 밀집 영역을 군집으로 보고 어디에도 안 속하는 거래(`-1`)를 이상 거래 후보로 검토하는 식으로 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [K-means](#k-means) | 중심 기반·K 필요·둥근 군집. DBSCAN은 밀도 기반·K 불필요 |
| [실루엣 점수](#silhouette-score) | 군집 품질 평가 지표. DBSCAN 결과의 평가에도 쓰나 잡음 처리 주의 |
| 이상치 탐지 | 목적. DBSCAN은 그 부산물로 잡음을 줄 수 있음 |

## 더 읽을거리
- [scikit-learn: Clustering — DBSCAN](https://scikit-learn.org/stable/modules/clustering.html) — 핵심 표본·eps·잡음 정의(직접 읽음).
