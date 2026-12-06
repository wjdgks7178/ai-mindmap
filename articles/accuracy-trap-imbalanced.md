# 정확도의 함정

> 정답 비율(정확도)은 한쪽 클래스가 압도적으로 많은 데이터에서 아무것도 찾지 못하는 모델에도 높은 점수를 준다. 불균형 데이터에서는 정확도 하나만 보면 속는다.

## 쉽게 말하면
사기 거래가 100건 중 1건이라면 "전부 정상"이라고만 답하는 직원도 99점이다. 점수는 높지만 사기를 한 건도 못 잡는다. 시험 점수만 보지 말고 "어떤 문제를 틀렸는지"를 봐야 한다.

## 자세히
- **수식**: 정확도 = (TP+TN)/(TP+TN+FP+FN). 재현율 = TP/(TP+FN). 정밀도 = TP/(TP+FP). 거짓 양성률 = FP/(FP+TN).
- **함정의 구조**: Google 머신러닝 단기 강좌의 예에서 한 클래스가 약 1%면 항상 음성이라 답하는 모델이 정확도 99%다. 참 양성이 0이라 재현율은 0이다.
- **언제 무엇을 쓰나**(같은 강좌): 균형 데이터의 대략적 진행 확인엔 정확도, 놓치면 비싼 경우(희귀 질병·침입종 탐지)는 재현율, 양성 판정이 믿을 만해야 하면 정밀도, 둘의 균형은 F1. 불균형에서는 F1이 정확도보다 낫다고 한다.
- **보정 지표**: scikit-learn의 `balanced_accuracy_score`는 클래스별 재현율의 평균으로 불균형에서 부풀려진 값을 피한다. 문서는 불균형 덕에 높게 나온 정확도가 이 지표에서는 1/클래스 수로 떨어진다고 설명한다(`adjusted=True`이면 무작위가 0).
- **실무 습관**: 항상 "모두 다수 클래스로 답하는 기준선"의 점수를 먼저 구해 비교한다. 혼동 행렬([confusion-matrix](#confusion-matrix))을 같이 본다.

## 그림으로 보기
```mermaid
flowchart LR
    D["1000건 중 사기 10건"] --> M["모델: 전부 정상이라 답함"]
    M --> A["정확도 99%"]
    M --> R["재현율 0%"]
```

```mermaid
flowchart TB
    S{"데이터가 균형인가?"} -->|"예"| AC["정확도 참고 가능"]
    S -->|"아니오"| O["재현율 · 정밀도 · F1 · 균형 정확도"]
```

## 예시
```python
from sklearn.metrics import accuracy_score, balanced_accuracy_score, recall_score
y_true = [0]*99 + [1]
y_pred = [0]*100
accuracy_score(y_true, y_pred)          # 0.99
balanced_accuracy_score(y_true, y_pred) # 0.5
recall_score(y_true, y_pred)            # 0.0
```
- 교육: 불량 1%인 생산라인 사례로 "전부 정상" 모델의 점수를 먼저 구하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정확도 | 맞힌 비율, 불균형에 취약 |
| [정밀도·재현율·F1](#precision-recall-f1) | 양성 클래스 중심 평가 |
| [균형 정확도](#balanced-accuracy) | 클래스별 재현율 평균 |
| [혼동 행렬](#confusion-matrix) | 네 가지 결과를 전부 보여 주는 표 |
| [클래스 불균형](#class-imbalance) | 함정이 생기는 원인 |

## 더 읽을거리
- [Classification: Accuracy, recall, precision (Google ML Crash Course)](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall) — 99% 정확도 예와 선택 기준.
- [scikit-learn Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html) — `balanced_accuracy_score` 설명.
