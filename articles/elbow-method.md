# 팔꿈치 방법

> K-means에서 **K(군집 수)를 1, 2, 3… 늘려 가며 군집 내 제곱합(inertia)을 그래프로 그리고, 감소가 급하게 꺾이는 지점("팔꿈치")을 K 후보로 고르는** 방법. K를 미리 모를 때 쓰는 가장 간단한 눈대중 도구다.

## 쉽게 말하면
**커피를 한 잔씩 더 마실 때의 졸음 줄어드는 정도**를 생각해 보자. 첫 두세 잔은 확 깨는데 그 뒤로는 더 마셔도 효과가 별로다. 효과가 급격히 줄어드는 지점이 "적당한 잔 수"다. K를 늘리면 군집 내 퍼짐은 계속 줄지만, 어느 순간부터는 그 이득이 작아진다.

## 자세히
(Yellowbrick `KElbowVisualizer` 문서, 직접 읽음)
- **그리는 법**: K의 범위(예: 2~10)마다 모델(보통 K-means)을 한 번씩 적합하고 점수를 계산해 **x축=K, y축=점수**로 그린다. 기본 지표 `distortion`은 각 점과 배정된 군집 중심 거리 제곱의 합([inertia](#inertia-wcss))으로, K가 커질수록 줄어든다. **줄어드는 폭이 평평해지는 곳**을 찾는다.
- **자동 탐지**: 도구는 최대 곡률 지점(knee/elbow)을 찾아 점선으로 표시한다. 편의 기능이므로 **그래프를 직접 보고 확인**한다.
- **다른 지표**: `silhouette`(평균 [실루엣 점수](#silhouette-score)), `calinski_harabasz`(군집 간 분산 / 군집 내 분산). 지표마다 가리키는 K가 다를 수 있으니 비교한다.
- **한계**: 데이터가 뚜렷이 뭉쳐 있지 않으면 곡선이 매끈해 **팔꿈치가 안 보인다**. 이때는 방법이 유용한 안내를 못 주는 것이며 BIC 같은 다른 점수로 군집화가 적절한지부터 확인하라고 문서는 권한다.
- **실무 팁(해석)**: 팔꿈치는 수학적 정답이 아니라 **후보**다. 후보 K를 몇 개 뽑아 실루엣을 보고, 마지막은 "군집이 업무 목적에 맞게 해석되는가"로 정한다.

## 그림으로 보기
```mermaid
xychart-beta
    title "K에 따른 inertia (예시 데이터)"
    x-axis ["1","2","3","4","5","6","7"]
    y-axis "inertia" 0 --> 100
    line [100,55,30,24,21,19,18]
```
```mermaid
flowchart LR
    K["K=2..10 반복 적합"] --> S["inertia 계산"]
    S --> G["곡선 그리기"]
    G --> E["꺾이는 지점 = K 후보"]
    E --> V["실루엣·업무 해석으로 확정"]
```

## 예시
```python
from yellowbrick.cluster import KElbowVisualizer
from sklearn.cluster import KMeans
viz = KElbowVisualizer(KMeans(n_init=10, random_state=0), k=(2, 10))
viz.fit(X); viz.show()      # 점선이 표시한 K를 후보로
```
위 예시 데이터(가상)에서는 K=3 이후 감소가 완만해져 3이 후보다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [실루엣 점수](#silhouette-score) | 분리도를 수치 하나로. 팔꿈치는 곡선의 꺾임을 눈으로 |
| [K-means](#k-means) | 군집을 만드는 알고리즘. 팔꿈치는 K 선택 보조 |
| 과적합 검증 곡선 | 지도학습에서 모델 복잡도 선택 곡선. 모양은 비슷하나 목적이 다름 |

## 더 읽을거리
- [Yellowbrick: Elbow Method](https://www.scikit-yb.org/en/latest/api/cluster/elbow.html) — 곡선 읽기·지표·한계(직접 읽음).
