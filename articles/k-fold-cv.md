# k-겹 교차검증

> 학습 데이터를 **k개 조각(fold)**으로 나눠, 조각을 하나씩 돌아가며 검증용으로 쓰고 나머지로 학습해 **k번의 점수를 평균**내는 평가 방법. 데이터가 적어도 데이터를 아껴 쓰면서 한 번의 운 좋은(나쁜) 분할에 흔들리지 않는 성능 추정을 얻는다.

## 쉽게 말하면
시험 공부 후 **모의고사를 5회 보는** 것이다. 문제집을 5등분해서 한 번은 1번 묶음으로 모의고사, 나머지 4개로 공부, 다음엔 2번 묶음으로 모의고사… 5번의 평균 점수가 "내 실력"이다. 한 번만 본 모의고사는 쉬운 문제가 나왔는지 운에 좌우되지만 다섯 번 평균은 훨씬 믿을 만하다.

## 자세히
(scikit-learn *Cross-validation* 문서, 직접 읽음)
- **왜 쓰나**: 학습에 쓴 데이터로 평가하면 **과적합으로 점수가 낙관적**이다. 따로 둔 검증 세트는 학습 표본을 줄이고, 한 번의 무작위 분할 결과에 좌우된다. 교차검증은 **검증 세트를 따로 떼지 않고**(최종 **테스트 세트는 따로 보관**) 학습 데이터를 효율적으로 쓴다.
- **절차**: 훈련 데이터를 k개 fold로 나눔 → 각 fold마다 k−1개로 학습, 남은 1개로 평가 → k개 점수의 **평균(과 표준편차)** 보고. 계산 비용은 늘지만 표본이 적을수록 데이터 낭비가 줄어 이득이다.
- **코드**: `cross_val_score(clf, X, y, cv=5)`가 fold별 점수를 준다. 정수 `cv`는 분류기에는 `StratifiedKFold`, 그 외에는 `KFold`. `scoring='f1_macro'`처럼 지표 변경, `cross_validate`는 여러 지표·소요 시간.
- **데이터 누수 주의**: 스케일러 같은 전처리를 **전체 데이터에 먼저 fit**하면 검증 fold의 정보가 학습에 새 들어간다. **`Pipeline`**으로 묶으면 각 학습 fold에서만 다시 fit한다.
- **분할 방식 고르기**
  - **StratifiedKFold**: 클래스 불균형일 때 각 fold가 **클래스 비율을 유지**(한 fold에 희귀 클래스가 0개인 문제를 방지).
  - **GroupKFold**: 같은 환자·사용자의 표본이 학습·평가에 나뉘어 들어가면 개인을 외우는 것이 성능처럼 보인다 → **그룹 단위로 분리**([그룹 분할](#group-split)).
  - **TimeSeriesSplit**: 시간 순서가 있는 데이터는 **과거로 학습, 미래로 평가**([시계열 분할](#time-series-split)). 섞지 않는다.
  - 기본 `KFold`는 섞지 않으며, 순서에 의미가 없을 때만 `shuffle=True`(+`random_state`).
- **해석(실무)**: 점수 평균뿐 아니라 **표준편차**를 본다. 편차가 크면 데이터가 적거나 분할에 민감하다는 신호.

## 그림으로 보기
```mermaid
flowchart LR
    D["학습 데이터"] --> F1["fold1: 검증 / 2~5 학습"]
    D --> F2["fold2: 검증 / 나머지 학습"]
    D --> F3["…"]
    D --> F5["fold5: 검증 / 나머지 학습"]
    F1 --> A["점수 5개 평균·표준편차"]
    F2 --> A
    F3 --> A
    F5 --> A
```
```mermaid
flowchart TD
    Q["데이터 성격"] --> Q1["클래스 불균형 → StratifiedKFold"]
    Q --> Q2["같은 사람 여러 표본 → GroupKFold"]
    Q --> Q3["시간 순서 → TimeSeriesSplit"]
```

## 예시
```python
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

clf = make_pipeline(StandardScaler(), SVC(C=1))   # 전처리가 fold마다 새로 fit
scores = cross_val_score(clf, X, y, cv=5, scoring="f1_macro")
print(f"{scores.mean():.2f} ± {scores.std():.2f}")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [검증 세트](#validation-set) | 한 번 나눈 고정 검증 데이터. 교차검증은 돌아가며 검증 |
| [하이퍼파라미터 튜닝](#hyperparameter-tuning) | 설정 고르기. 교차검증은 그때 쓰는 평가 수단 |
| [데이터 누수](#data-leakage) | 교차검증이 흔히 빠지는 함정 |
| 최종 테스트 세트 | 끝까지 보관해 마지막에 한 번만 평가 |

## 더 읽을거리
- [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) — k-fold 절차·누수·Stratified/Group/TimeSeries(직접 읽음).
