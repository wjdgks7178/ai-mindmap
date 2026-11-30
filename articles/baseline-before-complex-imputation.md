# 복잡한 대체 전에 기준선

> 결측을 채우는 방법(평균·KNN·반복 대체 등)이 복잡할수록 낫다고 가정하지 말고, **가장 단순한 처리를 기준선으로 먼저 재고**, 복잡한 방법이 그 기준선보다 **교차 검증 잡음보다 뚜렷하게** 나을 때만 채택하라는 원칙이다.

## 쉽게 말하면
출퇴근 길을 정할 때 새로 생긴 복잡한 환승 경로가 걸어가는 단순한 길보다 겨우 1분 빠르다면, 비 오는 날 헷갈릴 위험까지 따지면 단순한 길이 낫다. 복잡한 대체도 이득이 잡음 수준이면 유지 비용만 늘어난다.

## 자세히
(scikit-learn 문서의 결측 대체 비교 예제를 확인하고, 아래 결과는 이 세션에서 scikit-learn 1.9.1로 **직접 실행한 값**이다.)
- **문서의 비교 틀**: 예제는 풀 데이터(결측 없음)를 기준으로 0 대체, 평균 대체, `KNNImputer`, `IterativeImputer`(기본 `BayesianRidge`)를 비교하며 각 대체기에 `add_indicator=True`로 결측 지시 변수를 더한다. Diabetes·California housing의 일부 표본, 행의 약 75%에 한 변수씩 인위적 결측, `RandomForestRegressor`, 4겹 교차 검증이다. 문서는 결과를 막대 그래프로만 보이고 우열 결론을 텍스트로 제시하지 않았다. 또 스케일이 다른 변수에는 `RobustScaler`가 필요할 수 있다고 한다.
- **직접 실험 설정**: Diabetes 442건, 10개 변수, 모든 칸의 25%를 **MCAR로 삭제**, 5겹 교차 검증(같은 분할), MSE(낮을수록 좋음). 랜덤 포레스트 100그루와 `HistGradientBoostingRegressor`.
  | 방법 | MSE(평균 ± 겹 간 표준편차) |
  |---|---|
  | 결측 없는 원본 + RF(참조) | 3406 ± 419 |
  | 평균 대체 + RF | 3650 ± 291 |
  | 평균 대체 + 지시 변수 + RF | 3729 ± 331 |
  | KNN 대체 + RF | 3634 ± 320 |
  | 반복 대체 + RF | 3574 ± 277 |
  | HGB(결측 그대로 학습) | 4165 ± 698 |
- **읽는 법**: 반복 대체(3574)는 평균 대체(3650)보다 약 2% 낫지만 차이(약 76)가 **겹 간 표준편차(약 280~330)보다 훨씬 작다**. 즉 이 데이터에서 복잡한 대체의 이득은 잡음 수준이다(짝지은 검정은 하지 않았다). 지시 변수는 오히려 나빴고(MCAR라 정보가 없음), HGB가 가장 나빴다. 데이터가 작고(442건) 결측이 무작위일 때의 결과이므로 정보성 결측이나 대규모 데이터에서는 다를 수 있다.
- **절차(제안)**: ① 기준선: 평균(수치)·최빈값(범주) 대체 또는 결측을 그대로 받는 모델 ② 같은 교차 검증 분할로 복잡한 방법 비교 ③ 평균 차이가 **겹 간 표준편차나 반복 시드 변동보다 큰지** 확인 ④ 복잡한 방법은 서빙에서 같은 전처리를 재현해야 하는 부담(버전·상태 저장)을 비용으로 계산 ⑤ 채택 이유를 기록.
- 한계: 한 데이터·한 모델·한 결측 비율 결과다. 결측 비율이 높거나 변수 간 상관이 매우 강하면 반복 대체가 더 유리할 수 있다(일반 지식, 이 실험으로 확인하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  B["기준선: 평균 대체"] --> C["같은 CV로 복잡한 대체 비교"]
  C --> D{"차이 > 겹 간 표준편차?"}
  D -->|"예"| A["채택 + 서빙 재현 비용 검토"]
  D -->|"아니오"| K["기준선 유지"]
```
```mermaid
flowchart TD
  M["평균 3650 ± 291"] --> G["차이 76"]
  I["반복 3574 ± 277"] --> G
  G --> N["표준편차보다 훨씬 작음: 잡음 수준"]
```

## 예시
```python
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import SimpleImputer, IterativeImputer
from sklearn.pipeline import make_pipeline
base = make_pipeline(SimpleImputer(), RandomForestRegressor(random_state=0))
cand = make_pipeline(IterativeImputer(random_state=0), RandomForestRegressor(random_state=0))
```
- 교육: 같은 데이터에 시드를 5개 바꿔 돌려 "차이가 시드 변동보다 큰가"를 표로 정리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기준선 | 가장 단순한 처리의 성능 |
| 복잡한 대체 | 변수 간 관계를 이용해 값을 추정 |
| 결측 그대로 학습 | 모델이 결측을 직접 처리(HGB·XGBoost 등) |
| [결측 메커니즘](#missing-mechanism-mcar-mar-mnar) | 대체가 의존하는 가정 |

## 더 읽을거리
- [scikit-learn: Imputing missing values before building an estimator](https://scikit-learn.org/stable/auto_examples/impute/plot_missing_values.html) — 비교 틀과 설정. 결과 그래프는 텍스트로 확인 못 함.
