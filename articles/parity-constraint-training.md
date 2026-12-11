# 동등성을 학습 제약으로 쓰기

> 공정성 지표(예: 인구통계적 동등성, TPR 동등)를 **학습의 최적화 제약**으로 넣어, 정확도를 최대화하면서 집단 간 격차를 허용 한도 안에 가두는 방법. Fairlearn의 reductions 접근이 대표적이다.

## 쉽게 말하면
시험 점수를 높이되 "반별 평균 차이가 5점을 넘지 않게" 규칙을 걸고 공부 계획을 짜는 것과 같다. 목표(정확도)와 제약(격차 한도) 사이에서 균형점을 찾는다.

## 자세히
(Fairlearn 공식 문서 "Reductions" 및 "Fairness in ML" 기준)
- **reductions 접근**: `fit`과 `predict`(그리고 `fit`의 `sample_weight`)를 가진 어떤 **기반 추정기**든 감싼다. 제약 있는 문제를 **가중치를 바꾼 일련의 분류 문제**로 환원하므로 기반 모델은 제약을 몰라도 된다.
- **지원 제약(분류)**: `DemographicParity`, `TruePositiveRateParity`, `FalsePositiveRateParity`, `EqualizedOdds`, `ErrorRateParity`. (`ErrorRate`는 제약이 아니라 `ExponentiatedGradient`의 목적함수.)
- **허용 오차**: 위반을 어느 정도 허용한다. `difference_bound`(차이 기준) 또는 `ratio_bound`(+`ratio_bound_slack`) 중 **하나만** 지정. `ExponentiatedGradient`에서는 이 한도(엡실론)를 정확도-공정성 교환을 정하는 하이퍼파라미터로 다룬다.
- **알고리즘**:
  - `ExponentiatedGradient`: 가중치를 바꾼 데이터셋으로 기반 모델을 반복 재학습하고 결과 예측기들에 대한 **확률 분포**를 학습(`predictors_`, `weights_`). 예측이 무작위라 재현하려면 `predict(..., random_state=...)`. `predict_proba`는 없음. **학습 때 민감 특징이 필요**하지만 예측 때는 필요 없다.
  - `GridSearch`: 재가중·재라벨의 격자를 만들어 격자 점마다 예측기를 학습하고 `predictors_`로 교환 곡선을 직접 탐색.
- **코드 감각(문서)**: `ExponentiatedGradient(estimator=base, constraints=EqualizedOdds(difference_bound=0.01))` → `fit(X, y, sensitive_features=A)`.
- **한계**: 문서의 형식주의 함정 — 인구통계적 동등성과 equalized odds는 동시에 만족하지 못할 수 있다. 제약을 걸면 정확도가 떨어질 수 있고, 라벨 편향은 제약으로 해결되지 않는다. 지표 선택 자체가 가치 판단이다. 추론 시 민감 특징이 불필요하다는 점은 장점이지만 법적 검토는 별도다.
- **대안**: 사전 처리(데이터), 사후 처리([임계값 조정](#post-processing-threshold)).

## 그림으로 보기
```mermaid
flowchart LR
    D["학습 데이터 + 민감 특징"] --> R["reductions 래퍼"]
    R --> W["재가중 데이터셋 반복"]
    W --> B["기반 추정기 재학습"]
    B --> E["예측기 분포 학습"]
    E --> P["제약 한도 내 예측"]
```

## 예시
```python
from fairlearn.reductions import ExponentiatedGradient, EqualizedOdds
mit = ExponentiatedGradient(base_estimator, constraints=EqualizedOdds(difference_bound=0.01))
mit.fit(X_train, y_train, sensitive_features=A_train)
y_pred = mit.predict(X_test, random_state=42)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 학습 제약 | 학습 중 공정성을 최적화에 포함 |
| [사후 임계값 조정](#post-processing-threshold) | 학습 뒤 판정 기준만 조정 |
| 데이터 전처리 | 학습 전에 데이터를 고침 |
| 공정성 지표 | 측정 도구(제약은 그것을 목표로 삼음) |

## 더 읽을거리
- [Fairlearn: Reductions](https://fairlearn.org/main/user_guide/mitigation/reductions.html) — 제약·알고리즘·코드(열어서 읽음)
- [Fairlearn: Fairness in machine learning](https://fairlearn.org/main/user_guide/fairness_in_machine_learning.html) — 형식주의 함정(열어서 읽음)
