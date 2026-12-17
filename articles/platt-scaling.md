# Platt 스케일링 (시그모이드 보정)

> 분류 모델이 내놓은 점수 f를 **p = 1 / (1 + exp(A·f + B))** 라는 시그모이드 함수에 통과시켜 진짜 확률에 가깝게 고쳐 주는 방법. A, B 두 숫자만 학습한다.

## 쉽게 말하면
시험 점수와 합격 확률의 관계를 모르는 상태에서, 과거 데이터를 보고 "점수가 얼마면 합격률이 얼마"로 바꿔 주는 **환산표(S자 곡선)**를 만드는 일이다. 환산표의 모양은 S자로 정해 두고 기울기와 위치만 맞춘다.

## 자세히
(scikit-learn *Probability calibration*, 직접 읽음)
- **수식**: p(y=1|f) = 1 / (1 + exp(A f + B)). A, B는 **최대우도**로 맞춘다. 입력 f는 `predict_proba`가 있으면 그 확률의 로짓, 없으면 `decision_function` 점수.
- **가정**: 클래스별 점수가 같은 분산의 정규분포라는 식의 **대칭적 오차**를 암묵적으로 가정한다. 그래서 심하게 불균형하고 분산이 다른 문제에서는 잘 안 맞을 수 있다.
- **잘 맞는 경우**: 표본이 적을 때, 모델이 확신이 부족한(under-confident) 경향일 때, 높은 출력과 낮은 출력의 오차가 비슷할 때. 문서는 isotonic이 표본 약 1000개 이상에서 같거나 더 낫다는 연구(Niculescu-Mizil & Caruana)를 인용한다.
- **순위 보존**: 시그모이드는 엄격한 단조 함수라 점수 순서가 바뀌지 않아 **AUC가 유지**된다(isotonic은 동점이 생겨 바뀔 수 있음).
- **사용 요령**: 보정기는 분류기를 학습시킨 데이터와 **겹치지 않는 데이터**로 맞춘다(학습 데이터의 출력은 과신 상태). scikit-learn에서는 `CalibratedClassifierCV(method="sigmoid")`. 다중 클래스는 클래스별로 OvR 보정한 뒤 합이 1이 되게 재정규화. 다중 클래스에 더 자연스러운 방법은 온도 스케일링(softmax(z/T), 파라미터 1개, argmax 불변이라 정확도 불변).

## 그림으로 보기
```mermaid
flowchart LR
    M["분류기 점수 f"] --> S["시그모이드: A·f+B"]
    S --> P["보정된 확률 p"]
    H["보정용 별도 데이터"] -->|"A,B를 최대우도로 학습"| S
```
```mermaid
flowchart TD
    D{"보정 방법 선택"} -->|"표본 적음 / 대칭 오차"| PL["Platt 시그모이드"]
    D -->|"표본 약 1000+ / 임의 단조 왜곡"| IS["isotonic"]
    D -->|"다중 클래스·logit 있음"| TS["온도 스케일링"]
```

## 예시
```python
from sklearn.calibration import CalibratedClassifierCV
from sklearn.svm import LinearSVC
clf = CalibratedClassifierCV(LinearSVC(), method="sigmoid", cv=5)
clf.fit(X_train, y_train)
proba = clf.predict_proba(X_test)
```
SVM처럼 확률을 직접 내지 않는 모델의 점수를 확률로 바꿀 때 전통적으로 쓰인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [등위 회귀 보정](#isotonic-calibration) | 비모수 단조 계단 함수. 표본이 많을 때 유리 |
| [온도 스케일링](#temperature-scaling-calibration) | 파라미터 1개, 다중 클래스에 적합 |
| [Brier 점수](#brier-score) | 보정 후 확률 품질을 재는 지표 |
| [신뢰도 곡선](#reliability-diagram) | 보정 전후를 눈으로 확인 |

## 더 읽을거리
- [Probability calibration (scikit-learn)](https://scikit-learn.org/stable/modules/calibration.html) — sigmoid vs isotonic 비교표(직접 읽음).
