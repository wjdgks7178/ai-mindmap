# 설명된 분산 비율

> PCA에서 각 주성분이 전체 분산의 몇 %를 담는지를 나타내는 값. 큰 것부터 누적해서 "원본 정보의 90%를 유지하려면 성분이 몇 개 필요한가"로 차원 수 k를 정하는 데 쓴다.

## 쉽게 말하면
사진 여러 장을 한 장으로 요약한다고 하자. 첫 번째 요약 축이 전체 변화의 55%를 설명하고, 두 번째가 29%, 세 번째가 13%를 설명한다. 세 축만으로 97%가 복원된다면 나머지 17개 축은 사실상 잡음이다. 이 "몇 %를 설명하나"가 설명된 분산 비율이고, 누적합이 충분히 커지는 지점에서 차원을 자른다.

## 자세히
(scikit-learn `PCA` 공식 문서를 직접 읽고 정리, 수치는 직접 계산)
- **정의**: i번째 성분의 설명 분산 = σᵢ²/(n−1)(σᵢ는 평균 제거한 데이터의 특이값, [SVD](#svd-intro)). 비율 = 그 값 / 모든 성분의 합. `explained_variance_ratio_`는 "선택한 각 성분이 설명하는 분산의 비율" 배열이고, `n_components`를 지정하지 않으면 전부 저장되어 **합이 1.0**이다. `explained_variance_`는 (n_samples−1 자유도의) 분산 값 자체.
- **문서 예**: X = [[−1,−1],[−2,−1],[−3,−2],[1,1],[2,1],[3,2]]에서 `explained_variance_ratio_` = [0.9924, 0.0075].
- **k 정하는 법**: ① 누적 비율이 목표(90%·95%)를 처음 넘는 k ② 스크리 그림의 꺾이는 곳(elbow) ③ `PCA(n_components=0.95, svd_solver='full')`처럼 0~1 실수를 넣으면 **분산을 그 비율보다 크게 설명하는 최소 성분 수**를 자동 선택(`n_components_`에 저장) ④ `n_components='mle'`은 Minka의 최대우도로 차원 추정. 둘 다 `svd_solver='full'`이 필요하다.
- **직접 계산(20차원, 숨은 3차원 + 노이즈, 1,000행)**: 비율 [0.555, 0.289, 0.129, 0.002, 0.002, 0.002…], 누적 [0.555, 0.844, 0.973, 0.975…]. 90%·95%는 k=3이지만 **99%는 k=13**이 필요했다. 마지막 수 %는 노이즈 분산이라 높은 임계값은 성분을 많이 끌어온다.
- **solver 선택(auto)**: 특성<1000이고 표본이 10배 이상이면 covariance_eigh, 500×500보다 크고 성분 수가 최소 차원의 80% 미만이면 randomized, 그 외는 full.
- **주의**: 분산이 크다고 항상 중요한 정보는 아니다(스케일 큰 변수가 분산을 독차지). 표준화 후 PCA를 쓰는 경우가 많고, 분류에 중요한 정보가 작은 분산 방향에 있을 수도 있다(일반적 주의).

## 그림으로 보기
```mermaid
flowchart LR
    S["특이값 σᵢ"] --> E["설명 분산 σᵢ²/(n−1)"]
    E --> R["비율 = 각 값 / 합"]
    R --> C["누적 합"]
    C --> K["목표 임계값<br/>90%·95%를 넘는 최소 k"]
```

```mermaid
flowchart TB
    A["성분 1: 55.5%"] --> B["성분 2: 28.9%"]
    B --> C["성분 3: 12.9%<br/>누적 97.3%"]
    C --> D["성분 4~20: 각 0.2%<br/>노이즈"]
    C --> E["여기서 자름 k=3"]
```

## 예시
- `pca = PCA(n_components=0.95, svd_solver='full').fit(X); print(pca.n_components_)` → 95%를 유지하는 최소 차원.
- 임베딩 벡터 1,536차원을 검색용으로 128차원으로 줄일 때, 누적 분산 곡선을 보고 정보 손실을 가늠한다(응용 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [특이값 분해(SVD)](#svd-intro) | 비율을 계산하는 원재료 |
| 설명된 분산(`explained_variance_`) | 값 자체. 비율은 합을 1로 정규화 |
| [R²](#r-squared-geometry) | 회귀에서 설명된 변동의 비율. 같은 "설명한 몫" 개념 |
| 재구성 오차 | 버린 성분의 분산 합 = 1 − 누적 비율(데이터 분산 대비) |

## 더 읽을거리
- [scikit-learn: PCA API](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html) — n_components, explained_variance_ratio_, svd_solver
- [scikit-learn: Decomposing signals](https://scikit-learn.org/stable/modules/decomposition.html) — randomized PCA, 복잡도
