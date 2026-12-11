# Reductions 접근

> 공정성 제약이 있는 분류 문제를 **일련의 가중치가 바뀐 일반 분류 문제**로 환원(reduce)해, 제약을 모르는 기반 모델로 풀게 하는 방법. Fairlearn의 `ExponentiatedGradient`와 `GridSearch`가 구현이다.

## 쉽게 말하면
"반 평균 차이가 작아야 한다"는 복잡한 규칙이 있는 시험 준비를, 학생에게 규칙을 가르치지 않고 "이번 주는 이 과목에 더 가중치를 주고 공부해"라는 일련의 단순 과제로 쪼개 시키는 것이다. 각 주의 공부(분류기 학습)는 평범하지만 가중치를 조절해 가며 결과적으로 규칙을 만족시킨다.

## 자세히
(Fairlearn 공식 문서 "Reductions" 기준)
- **구조**: `fit`과 `predict`(그리고 `fit`의 `sample_weight` 인자)를 가진 **어떤 기반 추정기든** 감싼다. 제약 있는 문제를 **가중 재학습의 반복**으로 바꾸므로 기반 모델은 공정성 제약을 몰라도 된다.
- **제약 종류(분류)**: `DemographicParity`, `TruePositiveRateParity`, `FalsePositiveRateParity`, `EqualizedOdds`, `ErrorRateParity`. `ErrorRate`는 `ExponentiatedGradient`의 **목적함수**이지 제약이 아니다.
- **허용 오차**: `difference_bound`(차이 기준) 또는 `ratio_bound`(+`ratio_bound_slack`) 중 **하나만**. `ExponentiatedGradient`에서는 이 한도(엡실론)를 정확도-공정성 교환을 정하는 **하이퍼파라미터**로 본다.
- **`ExponentiatedGradient`**: 가중치를 바꾼 데이터셋으로 기반 모델을 반복 재학습하고 결과 예측기들 위의 **확률 분포**를 학습한다(`predictors_`, `weights_`). 예측이 **무작위**라 재현하려면 `predict(..., random_state=...)`. `predict_proba`는 없고 기반 모델들의 확률을 평균하는 것도 지원되지 않는다. **민감 특징은 학습 때만 필요**하고 예측 때는 필요 없다.
- **`GridSearch`**: 재가중·재라벨의 **격자**를 만들어 격자 점마다 예측기를 하나씩 학습하고 `predictors_`로 노출해 **교환 곡선(정확도 vs 격차)**을 직접 탐색하게 한다. ExponentiatedGradient보다 단순하다.
- **언제 쓰나**: 사후 임계값 조정이 불가하거나 모델 구조를 유지하고 싶을 때, 정확도-공정성 교환 곡선을 보고 싶을 때. 사후 처리는 [임계값 조정](#post-processing-threshold), 제약 학습의 개요는 [동등성을 학습 제약으로](#parity-constraint-training).
- **한계**: 정확도 하락, 학습 비용 증가(반복 재학습), 라벨 편향은 그대로, 지표 간 양립 불가([기저율 차이](#base-rate-difference)).

## 그림으로 보기
```mermaid
flowchart LR
    D["데이터 + 민감 특징"] --> W["가중치 재설정"]
    W --> B["기반 추정기 학습"]
    B --> V["공정성 위반도 측정"]
    V --> W
    V --> E["예측기 분포 / 격자 모음"]
```

## 예시
```python
from fairlearn.reductions import GridSearch, DemographicParity
mit = GridSearch(base_estimator, constraints=DemographicParity(), grid_size=10)
mit.fit(X, y, sensitive_features=sf)
y_pred = mit.predict(X)
# mit.predictors_ 로 교환 곡선 탐색
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Reductions | 학습 중 재가중으로 제약 만족 |
| 사후 처리 | 학습 뒤 임계값 조정 |
| ExponentiatedGradient | 예측기 분포, 무작위 예측 |
| GridSearch | 격자별 예측기, 교환 곡선 탐색 |

## 더 읽을거리
- [Fairlearn: Reductions](https://fairlearn.org/main/user_guide/mitigation/reductions.html) — 제약·알고리즘·코드(열어서 읽음)
