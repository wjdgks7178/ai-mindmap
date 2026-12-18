# K-means

> 데이터를 **K개의 무리**로 나누는 가장 대표적인 군집화 알고리즘. 무리마다 중심(centroid)을 두고, "각 점을 가까운 중심에 배정 → 중심을 무리의 평균으로 이동"을 되풀이해 무리 안의 거리 제곱합(inertia)을 줄인다. 정답 라벨이 필요 없는 비지도 학습이다.

## 쉽게 말하면
**학교 운동장에 K개의 깃발을 꽂고 학생들이 가장 가까운 깃발 아래 모이는** 놀이다. 모인 학생들의 한가운데로 깃발을 옮기고, 다시 학생들이 더 가까운 깃발로 이동한다. 깃발이 더 이상 크게 움직이지 않으면 끝난다.

## 자세히
(scikit-learn *Clustering* 문서, 직접 읽음)
- **목표**: N개 표본을 K개 군집으로 나누되 **inertia(군집 내 제곱합, 각 점과 소속 중심 거리의 제곱 합)**를 최소화한다.
- **Lloyd 알고리즘**: ① K개 중심 초기화 ② 각 표본을 가장 가까운 중심에 배정 ③ 각 중심을 배정된 표본의 평균으로 갱신 ④ 중심 이동이 허용치(`tol`) 이하가 될 때까지 ②~③ 반복. scikit-learn은 목적함수 감소가 아니라 **중심 이동량**을 기준으로 멈춘다.
- **지역 최솟값**: 항상 수렴하지만 초기 중심에 따라 **지역 최솟값**에 갇힌다. 그래서 초기화를 바꿔 여러 번 돌리고, 중심을 서로 멀리 놓는 **k-means++**(`init='k-means++'`)가 무작위보다 보통 낫다.
- **한계**: ① **볼록하고 등방성인(둥근) 군집**을 가정 → 길쭉하거나 구불구불한 모양에 약함 ② inertia는 정규화되지 않아 **고차원에서 유클리드 거리가 부풀려진다**([차원의 저주](#curse-of-dimensionality)) → 먼저 PCA로 차원을 줄이면 도움 ③ **K를 미리 정해야** 함([팔꿈치 방법](#elbow-method)·[실루엣 점수](#silhouette-score)로 고름).
- **규모**: 표본이 많아도 잘 확장되며, 아주 큰 데이터는 `MiniBatchKMeans`(작은 묶음으로 중심 갱신)로 빠르게, 품질은 약간 희생한다.
- **전처리(해석)**: 거리 기반이므로 특성의 단위가 다르면 큰 단위가 지배한다 → 표준화 후 사용.

## 그림으로 보기
```mermaid
flowchart TD
    I["K개 중심 초기화<br/>k-means++"] --> A["각 점을 가장 가까운 중심에 배정"]
    A --> U["중심을 무리 평균으로 이동"]
    U --> C{"중심이 거의 안 움직임?"}
    C -- 아니오 --> A
    C -- 예 --> E["군집 확정"]
```
```mermaid
flowchart LR
    S["고객 구매 데이터"] --> K["K-means K=3"]
    K --> G1["무리 1: 가끔 큰 구매"]
    K --> G2["무리 2: 자주 소액"]
    K --> G3["무리 3: 휴면"]
```

## 예시
```python
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
X = StandardScaler().fit_transform(customers[["recency","frequency","spend"]])
km = KMeans(n_clusters=3, init="k-means++", n_init=10, random_state=0).fit(X)
customers["segment"] = km.labels_
print(km.inertia_)
```
고객 마케팅에서 구매 패턴이 비슷한 고객을 묶어 메시지를 다르게 보내는 데 쓴다(교육 소재로 적합).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [DBSCAN](#dbscan) | 밀도 기반, K를 정하지 않고 임의 모양·잡음 처리. K-means는 둥근 군집·K 필요 |
| [계층적 군집화](#hierarchical-clustering) | 덴드로그램으로 병합 과정을 보여 줌. K-means는 한 번에 K개로 분할 |
| 분류(classification) | 라벨을 학습. K-means는 라벨 없이 묶기만 함 |

## 더 읽을거리
- [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) — K-means·DBSCAN·실루엣 정의(직접 읽음, 마지막 약 15%는 못 읽음).
