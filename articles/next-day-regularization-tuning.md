# 다음 날 성능 기준 정규화 튜닝

> 정규화 강도(과적합을 누르는 정도)를 무작위로 떼어 둔 검증 데이터가 아니라, 학습 이후 시점의 데이터(다음 날 데이터) 성능이 최대가 되도록 고르는 방법.

## 쉽게 말하면
오늘 시험 문제와 같은 범위에서 낸 모의고사로 공부 방법을 고르면 실제 내일 시험 점수와 어긋난다. 내일 시험과 가까운 "내일 모의고사"로 공부 강도를 정해야 실전에 맞다.

## 자세히
- **권고(Rules of ML 규칙 37, 문서 2026-12 열람)**: "정규화를 **다음 날 성능**이 최대가 되도록 조정하라." 보류(holdout) 성능과 다음 날 성능 사이에는 항상 차이가 있고, 큰 하락은 일부 특징이 시간에 민감하다는 신호일 수 있다([시간 민감 특징 점검](#time-sensitive-feature-audit)). 규칙 33도 학습 데이터 이후에 모은 데이터로 성능을 재라고 한다.
- **왜 보류 세트로는 부족한가**: 무작위로 떼어 낸 보류 세트는 학습 데이터와 같은 시기에서 나와 비슷하다. 서비스는 앞으로 올 데이터를 예측하므로 시간이 지나면서 달라지는 부분을 정규화가 얼마나 견디는지 봐야 한다. 시간 순서 데이터에 일반 KFold나 셔플을 쓰면 시간적으로 가까운 샘플이 학습·검증에 섞여 검증 점수가 부풀려진다(scikit-learn 문서).
- **방법**:
  1. 학습 구간과 그 다음 구간(다음 날 또는 다음 주)을 시간순으로 나눈다. scikit-learn `TimeSeriesSplit`은 앞쪽 k개 접힘으로 학습하고 그다음 접힘으로 시험하며 학습 세트가 점점 커진다. `gap`으로 학습과 시험 사이 간격을 둘 수 있다.
  2. 정규화 강도 후보(예: 릿지의 `alpha`를 `logspace(-6, 6, 13)`)로 학습하고 **다음 구간 성능**으로 고른다. 릿지는 `min ||Xw−y||² + α||w||²`이며 α가 클수록 계수가 더 작아져 공선성에 강하다(scikit-learn 문서). `RidgeCV`의 기본 교차검증은 Leave-One-Out이므로 시계열에는 직접 시간순 분할을 만들어 `GridSearchCV(cv=TimeSeriesSplit(...))`를 쓰는 것이 맞다(이 부분은 문서 내용에서 이끌어 낸 일반 권고다).
  3. 선택한 α로 다시 학습하고 마지막 구간으로 최종 확인한다.
- **다른 정규화**: 트리 모델의 최소 잎 크기, 신경망의 드롭아웃·가중치 감쇠·조기 종료도 같은 기준으로 고른다.
- **주의**: 다음 구간이 이벤트(명절, 장애)로 특이하면 과적합을 부른다. 여러 시점에서 평균하고 최종 성능은 별도 구간으로 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
A["학습 구간 1~k"] --> B["정규화 후보별 학습"]
B --> C["다음 구간 k+1 성능 측정"]
C --> D["성능 최대 후보 선택"]
D --> E["전체 학습 후 마지막 구간 확인"]
```

## 예시
```python
from sklearn.model_selection import TimeSeriesSplit, GridSearchCV
from sklearn.linear_model import Ridge
import numpy as np
gs = GridSearchCV(Ridge(),
                  {"alpha": np.logspace(-3, 3, 7)},
                  cv=TimeSeriesSplit(n_splits=5, gap=1),
                  scoring="neg_mean_squared_error")
gs.fit(X, y)  # X, y는 시간순으로 정렬된 데이터
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 다음 날 기준 튜닝 | 학습 이후 구간 성능으로 정규화 선택 |
| 무작위 K겹 교차검증 | 시간 순서를 무시(시간 데이터엔 부적절) |
| [재학습 주기](#retraining-frequency) | 얼마나 자주 새로 학습하는가 |
| 조기 종료 | 학습 중 검증 손실이 오르면 멈춤(정규화의 한 형태) |

## 더 읽을거리
- [Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) — 규칙 33, 37
- [scikit-learn: Cross-validation of time series data](https://scikit-learn.org/stable/modules/cross_validation.html#time-series-split) — TimeSeriesSplit
- [scikit-learn: Ridge regression](https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression-and-classification) — 정규화 강도 α
