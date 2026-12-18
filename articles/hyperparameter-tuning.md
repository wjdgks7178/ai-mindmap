# 하이퍼파라미터 튜닝

> 데이터에서 **학습되지 않고 사람이 정해 주는 설정값**(하이퍼파라미터)을 **검증 점수가 좋아지는 값으로 고르는 작업**. 격자 탐색·무작위 탐색·단계적 절반 제거 같은 방법이 있고, 고르는 데 쓰지 않은 **별도 평가 세트**로 마지막 성능을 확인하는 것이 원칙이다.

## 쉽게 말하면
**오븐 온도와 시간 정하기**다. 반죽(데이터)에서 배우는 것이 아니라 요리사가 정하는 값이다. 온도·시간 조합을 몇 번 구워 보고(교차검증) 가장 잘 나온 설정을 택한다. 하지만 그 설정을 고른 반죽으로만 "성공!"이라 하면 안 되고, 새 반죽으로 한 번 더 구워 확인해야 한다.

## 자세히
(scikit-learn *Tuning the hyper-parameters of an estimator*, 직접 읽음)
- **정의**: 하이퍼파라미터는 추정기가 데이터에서 배우지 않고 **생성자에 넘기는 값**(예: SVC의 `C`·`kernel`·`gamma`, Lasso의 `alpha`). 탐색에는 ① 추정기 ② 파라미터 공간 ③ 후보 선택 방법 ④ 교차검증 방식과 점수 함수가 필요하다. 보통 **일부 파라미터만** 큰 영향을 준다.
- **GridSearchCV(전수 탐색)**: `param_grid`의 모든 조합을 시험한다(격자 목록 여러 개 가능).
- **RandomizedSearchCV(무작위 표집)**: 분포나 목록에서 `n_iter`개 후보를 뽑는다. 장점: 예산(`n_iter`)이 **파라미터 수와 무관**, 성능에 영향이 없는 파라미터를 더해도 효율이 떨어지지 않음. **연속값에 유리**하고, 규모 성격의 값(`C`, `gamma`)은 **로그 균등 분포**(`loguniform`)로 뽑는다.
- **Successive Halving**: 처음엔 **적은 자원**(보통 학습 표본)으로 모든 후보를 시험하고 **상위만** 더 많은 자원으로 올린다. `factor`(>1, 3이 흔히 좋음)로 속도를 정하며 아직 **실험적 API**라 명시적으로 활성화해야 한다.
- **모범 사례**: 개발 데이터에서 **교차검증으로 튜닝**하고, 탐색이 **본 적 없는 보류 세트**로 평가한다([k-겹 교차검증](#k-fold-cv)). 튜닝 절차 전체의 엄밀한 추정은 중첩 교차검증. 불균형 데이터에서는 정확도가 무의미할 수 있어 `scoring`을 고른다. 여러 지표를 쓰면 `refit`에 기준 지표를 지정한다. `best_params_`가 최적 조합, `best_estimator_`는 그 설정으로 **전체 개발 데이터에 다시 학습**한 모델이다.
- **검증 데이터 과적합(해석)**: 같은 데이터로 탐색을 반복하면 우연히 그 데이터에 맞는 설정을 고르게 되어 CV 점수가 **낙관적**이다 — 그래서 보류 세트가 필요하다.
- **LLM 시대의 대응(해석)**: 프롬프트·온도·청크 크기·top-k 같은 **설정 선택**도 같은 구조다. 개발용 질문으로 후보를 비교하고 **따로 둔 평가 질문**으로 최종 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
    D["전체 데이터"] --> DEV["개발 데이터"]
    D --> EVAL["보류 평가 세트<br/>끝까지 보관"]
    DEV --> S["탐색: 후보 설정 × 교차검증"]
    S --> B["best_params_ 선택·재학습"]
    B --> E["보류 세트로 최종 점수"]
    EVAL --> E
```
```mermaid
flowchart LR
    G["격자: 모든 조합"] --> N["조합 수가 폭증"]
    R["무작위: n_iter개 표집"] --> F["예산 고정, 연속값에 유리"]
    H["절반 제거: 적은 자원으로 거르기"] --> F
```

## 예시
```python
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.svm import SVC
from scipy.stats import loguniform

X_dev, X_eval, y_dev, y_eval = train_test_split(X, y, random_state=0)
search = RandomizedSearchCV(
    SVC(kernel="rbf"),
    {"C": loguniform(1e0, 1e3), "gamma": loguniform(1e-4, 1e-3)},
    n_iter=30, cv=5, scoring="f1_macro", n_jobs=-1, random_state=0,
).fit(X_dev, y_dev)
print(search.best_params_, search.score(X_eval, y_eval))   # 마지막에 한 번만 평가
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 파라미터(가중치) | 학습 중 데이터에서 배움. 하이퍼파라미터는 사람이 정함 |
| [k-겹 교차검증](#k-fold-cv) | 튜닝 때 쓰는 평가 수단 |
| [검증 세트](#validation-set) | 튜닝용 평가 데이터. 최종 테스트 세트와 구분 |
| [과적합](#overfitting) | 튜닝을 같은 데이터로 반복하면 검증 데이터에 과적합 가능 |

## 더 읽을거리
- [scikit-learn: Tuning the hyper-parameters of an estimator](https://scikit-learn.org/stable/modules/grid_search.html) — Grid/Random/Halving, 모범 사례(직접 읽음).
