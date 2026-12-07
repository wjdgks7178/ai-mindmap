# 로버스트 스케일링

> 평균·표준편차 대신 중앙값과 사분위 범위(IQR)로 중심과 크기를 맞추는 스케일링. 극단적인 이상치가 있어도 나머지 데이터의 눈금이 망가지지 않는다.

## 쉽게 말하면
동네 평균 소득을 구하는데 이웃에 억만장자가 한 명 살면 평균이 확 올라가 모두가 가난해 보인다. 중앙값(한가운데 사람)과 사분위 범위(중간 절반이 퍼진 폭)를 쓰면 억만장자가 있어도 보통 사람들의 눈금은 그대로다.

## 자세히
(scikit-learn 예제 「Compare the effect of different scalers on data with outliers」와 Wikipedia 「Feature scaling」을 읽고 정리, 수치는 직접 계산)
- **공식(위키)**: `x′ = (x − Q2) / (Q3 − Q1)`, 즉 중앙값을 빼고 IQR로 나눈다. 이상치에 강하도록 설계됐다.
- **scikit-learn(예제)**: `RobustScaler(quantile_range=(25, 75))`. 중심·크기를 백분위수로 정하므로 소수의 큰 이상치에 영향받지 않는다. 문서 본문은 중앙값 사용을 직접 쓰지 않는다(라이브러리 기본 동작).
- **예제의 캘리포니아 주택 결과**: StandardScaler는 이상치가 평균·표준편차를 왜곡해 소득은 대략 [−2, 4], 평균 점유 인원은 약 [−0.2, 0.2]로 눌려 특징 스케일이 크게 다르다. MinMaxScaler는 점유 인원의 정상값을 약 [0, 0.005]로 압축한다. RobustScaler는 두 특징이 대략 [−2, 3] 범위에서 비슷한 스케일이 되고, 이상치는 변환 후에도 남는다.
- **권장(예제)**: 이상치를 그대로 두되 눈금을 지배하지 못하게 하려면 RobustScaler, 이상치가 적을 때만 Standard/MinMax, 이상치를 경계로 잘라 내려면 QuantileTransformer(극단값에서 포화 가능), 정규분포에 가깝게 만들려면 PowerTransformer. 트리 계열은 스케일링에 둔감해 대개 필요 없다.
- **직접 실험**: 정상 데이터 990개(평균 50, σ=5)에 이상치 10개(평균 500)를 섞었다(1%). 전체 평균 54.2, 표준편차 44.6(정상 데이터만이면 49.8, 4.9)으로 표준편차가 9배 부풀지만 중앙값 49.7과 IQR 6.6은 정상 데이터(49.7, 6.5)와 거의 같다. 정상 990개의 변환 후 폭은 Standard −0.53~0.25(표준편차 0.109), MinMax 0.00~0.06(0.009), Robust −2.90~2.35(0.735)로 Robust만 눈금이 살아 있었다.
- **한계(해석)**: 이상치가 실제로는 중요한 신호일 때(사기 탐지)는 스케일링이 아니라 별도 처리가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    X["원본 x"] --> M["중앙값 빼기"] --> D["IQR로 나누기"] --> R["정상 구간은 −3~3 안팎"]
```

```mermaid
flowchart TB
    O["이상치 1%"] --> S["Standard: σ가 9배로 커져 눈금 붕괴"]
    O --> MM["MinMax: 정상값이 0 근처에 압축"]
    O --> RB["Robust: 정상값 눈금 유지"]
```

## 예시
```python
from sklearn.preprocessing import RobustScaler
Xs = RobustScaler(quantile_range=(25, 75)).fit(X_train).transform(X_test)
```
소득·거래 금액처럼 꼬리가 긴 특징에 먼저 시도한다(일반적 관행).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [특징 표준화](#feature-standardization) | 평균·σ 기반. 이상치에 민감 |
| [Min-Max 스케일링](#min-max-scaling) | 최솟값·최댓값 기반. 이상치에 가장 민감 |
| QuantileTransformer | 이상치를 경계로 잘라 분포 모양을 바꿈 |

## 더 읽을거리
- [scikit-learn: Compare scalers with outliers](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_all_scaling.html) — 세 스케일러의 이상치 영향 비교
- [Wikipedia: Feature scaling](https://en.wikipedia.org/wiki/Feature_scaling) — 로버스트 스케일링 공식
