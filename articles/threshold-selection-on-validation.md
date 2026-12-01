# 검증 데이터로 임계값 선택

> 분류 모델의 "양성으로 판정하는 기준점(임계값)"은 **학습에 쓰지 않은 검증 데이터**(또는 교차검증 폴드)에서 고르고, 최종 성능은 그와도 분리된 시험 데이터로 잰다. 같은 데이터로 학습과 임계값 선택을 같이 하면 과적합한다.

## 쉽게 말하면
시험 문제를 미리 보고 합격선을 정하면 그 시험에서는 완벽해 보이지만, 새 시험에서는 맞지 않는다. 합격선은 처음 보는 연습 시험(검증 데이터)에서 정하고, 진짜 시험(시험 데이터)은 마지막까지 아껴 둬야 한다.

## 자세히
(scikit-learn 사용자 가이드 "Tuning the decision threshold for class prediction"를 읽고 정리. 실험은 내가 직접 돌린 값.)
- **기본값의 문제(문서)**: predict_proba의 0.5, decision_function의 0 같은 기본 임계값은 "하드코딩"된 것이라 대부분의 사용 사례에 이상적이지 않다. 예컨대 종양 탐지는 재현율을 위해 임계값을 낮춰야 할 수 있다.
- **TunedThresholdClassifierCV(문서)**: 내부 교차검증으로 지정한 지표를 최대화하는 임계값을 찾는다. 기본은 5겹 층화 교차검증, 기본 지표는 균형 정확도이며 문서는 용도에 맞는 지표를 고르라고 경고한다. 양성 클래스가 1이 아니면 `make_scorer(..., pos_label=...)`를 쓴다.
- **금지 규칙(문서)**: "분류기를 학습한 데이터와 같은 데이터로 임계값을 조정하면 과적합 위험이 있으니 절대 하지 말라." 이미 학습된 분류기와 새 검증 세트를 쓸 때만 `cv="prefit"`을 쓴다. 수동 임계값은 `FixedThresholdClassifier`와 `FrozenEstimator`로 감싸 재학습을 막는다.
- **직접 실험**(양성 10%, n=6,000, 랜덤 포레스트 300그루, 학습/검증/시험으로 분리, F1 최대 임계값 선택):
  | 임계값을 고른 데이터 | 선택된 임계값 | 그 데이터에서의 F1 | 시험 데이터 F1 |
  |---|---|---|---|
  | 학습 데이터 | 0.573 | 1.000 | 0.010 |
  | 검증 데이터 | 0.230 | 0.300 | 0.292 |
  학습 데이터에서는 모델이 정답을 외워 점수가 완벽해 보이므로 높은 임계값이 최적이라 착각하고, 시험에서는 양성을 거의 못 잡는다(F1 0.01). 검증 데이터에서 고르면 선택 때의 점수 0.300과 시험 점수 0.292가 거의 맞는다. 합성 데이터·특정 모델의 결과다.
- **절차(제안)**: ① 데이터를 학습/검증/시험으로 나눈다(작으면 교차검증) ② 검증에서 곡선 그리고 업무 비용에 맞는 임계값 선택([PR 곡선으로 목표 지점 정하기](#pr-curve-target-selection)) ③ 임계값을 고정해 시험에서 한 번만 평가 ④ 집단별 시험 성능도 확인 ⑤ 선택한 임계값과 그 데이터 이름을 기록.

## 그림으로 보기
```mermaid
flowchart LR
  D["전체 데이터"] --> TR["학습: 모델 훈련"]
  D --> VA["검증: 임계값 선택"]
  D --> TE["시험: 최종 평가 1회"]
  TR --> VA
  VA --> TE
```
```mermaid
flowchart TD
  X["같은 데이터로 훈련과 임계값 선택"] --> Y["과적합 임계값"]
  Y --> Z["새 데이터에서 성능 급락"]
```

## 예시
```python
from sklearn.model_selection import TunedThresholdClassifierCV
from sklearn.metrics import make_scorer, f1_score
model = TunedThresholdClassifierCV(clf, scoring=make_scorer(f1_score), cv=5)
model.fit(X_train, y_train)
print(model.best_threshold_)       # 내부 교차검증으로 고른 임계값
# 시험 데이터는 마지막에 한 번만
```
- 스팸 필터: 검증 메일 묶음에서 오차단 비용을 보며 임계값을 고르고, 다음 달 메일로 확인한다.
- 교육: 학습 데이터로 임계값을 골랐을 때와 검증 데이터로 골랐을 때 시험 점수를 나란히 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 학습 데이터 | 모델 가중치를 맞춤 |
| 검증 데이터 | 임계값·하이퍼파라미터 선택 |
| 시험 데이터 | 최종 성능 1회 측정 |
| [PR 곡선 동작점](#pr-curve-target-selection) | 임계값의 목표를 정하는 방법. 이 글은 어느 데이터로 고를지 |

## 더 읽을거리
- [scikit-learn: Tuning the decision threshold for class prediction](https://scikit-learn.org/stable/modules/classification_threshold.html) — TunedThresholdClassifierCV, prefit 경고.
