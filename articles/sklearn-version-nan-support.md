# 버전별 NaN 지원 변화

> scikit-learn에서 "NaN을 그대로 넣어도 되는 모델"의 목록은 버전마다 늘어났다. 지원 여부는 문서의 목록이나 추정기 태그(`allow_nan`)로 설치한 버전에서 직접 확인해야 한다.

## 쉽게 말하면
가전제품의 "지원 기능" 표가 새 모델이 나올 때마다 바뀌는 것과 같다. 예전 설명서만 믿고 "이 기능은 안 돼"라고 단정하면 틀릴 수 있다. 내 집에 설치된 제품의 설명서를 봐야 한다.

## 자세히
(scikit-learn 저장소 `doc/whats_new/v0.22`~`v1.9.rst`와 설치한 scikit-learn 1.9.1을 2026-11-29에 직접 확인.)
- **버전별 도입(릴리스 노트)**
  - **0.22**: `HistGradientBoostingClassifier/Regressor`가 학습·예측에서 결측값을 기본 지원하고 무한값도 지원한다.
  - **1.3**: `DecisionTreeClassifier/Regressor`가 `splitter='best'`이고 criterion이 gini·entropy·log_loss(분류) 또는 squared_error·friedman_mse·poisson(회귀)일 때 결측을 지원(MajorFeature).
  - **1.4**: `RandomForestClassifier/Regressor`가 같은 criterion 조건에서 결측 지원. 또한 Voting·Stacking 추정기는 모든 하위 추정기가 지원하면 결측을 지원하도록 태그 수정.
  - **1.6**: `ExtraTreesClassifier/Regressor`와 `ExtraTreeClassifier/Regressor`가 결측 지원(결측 샘플을 무작위로 왼쪽/오른쪽 자식으로 보냄).
  - **1.9**: 트리·랜덤 포레스트 회귀기에서 `criterion="absolute_error"`도 결측을 지원(그 결과 모든 criterion 옵션이 결측 지원).
- **직접 확인(scikit-learn 1.9.1, `allow_nan` 태그가 켜진 추정기 28개)**: Bagging 분류·회귀, DecisionTree·ExtraTree·ExtraTrees·RandomForest의 분류·회귀, HDBSCAN, HistGradientBoosting 분류·회귀, IsolationForest, KNNImputer, MaxAbsScaler, MinMaxScaler, MissingIndicator, OneHotEncoder, OrdinalEncoder, PowerTransformer, QuantileTransformer, RandomTreesEmbedding, RobustScaler, SimpleImputer, StandardScaler, TargetEncoder, VarianceThreshold.
- **함정**: 기본 지원이어도 모든 하이퍼파라미터 조합이 지원되는 것은 아니다(예: 트리는 criterion 조건이 붙는다). 파이프라인에서 NaN을 흘리려면 모든 단계가 `allow_nan`이어야 한다.
- **확인 방법(제안)**
```python
from sklearn.utils import all_estimators, get_tags
[n for n, c in all_estimators() if get_tags(c()).input_tags.allow_nan]
```
  버전 차이에 따라 `get_tags`의 경로·속성명이 다를 수 있다. 문서의 "Estimators that handle NaN values" 절도 설치 버전에 맞는 문서로 본다.
- **한계**: 위 릴리스 노트 인용은 개별 항목이며 모든 변경 이력을 망라하지 않는다(1.5·1.7에서는 관련 항목을 못 찾았으나 부재를 증명한 것은 아님).

## 그림으로 보기
```mermaid
flowchart LR
  A["0.22<br/>HistGradientBoosting"] --> B["1.3<br/>DecisionTree"]
  B --> C["1.4<br/>RandomForest"]
  C --> D["1.6<br/>ExtraTrees"]
  D --> E["1.9<br/>absolute_error 지원"]
```
```mermaid
flowchart TD
  Q["내 모델이 NaN을 받나?"] --> V["설치 버전 확인"]
  V --> T["allow_nan 태그·문서 목록"]
  T --> P["파이프라인 전 단계도 확인"]
```

## 예시
- 오래된 블로그가 "RandomForest는 NaN을 못 받는다"고 해도 1.4 이상에서는 조건부로 받는다. 설치 버전에서 위 코드로 확인.
- 교육 활용: "정보의 유통기한"을 보여 주는 사례로 버전·날짜 명시 습관을 교육.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 버전별 NaN 지원 | 모델이 기본으로 받아주는지의 역사 |
| [NaN 분기 방향](#nan-split-direction) | 받아 준 뒤 어떻게 처리하는지 |
| [NaN 지원 모델 목록](#nan-support-model-list) | 현재 목록 자체 |

## 더 읽을거리
- [scikit-learn whats_new 디렉터리 (GitHub)](https://github.com/scikit-learn/scikit-learn/tree/main/doc/whats_new) — 버전별 릴리스 노트.
- [scikit-learn 문서 소스: impute.rst (GitHub)](https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/impute.rst) — NaN 지원 추정기 절.
