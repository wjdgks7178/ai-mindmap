# scikit-learn Pipeline

> 전처리 단계와 모델을 **하나의 객체로 묶어** `fit`·`predict`를 한 번에 호출하게 하는 도구. 교차 검증에서 각 폴드마다 전처리도 **학습 부분으로만** 다시 학습하게 해서 테스트 데이터 정보가 새는 **데이터 누수**를 구조적으로 막는다.

## 쉽게 말하면
요리를 "재료 손질 → 양념 → 굽기" 순서 카드로 만들어 두는 것과 같다. 한 장의 카드로 처음부터 끝까지 하면 실수로 손질 단계를 빼먹거나, 시식한 사람(테스트 데이터)의 취향을 양념에 미리 반영해 버리는 실수가 줄어든다. 카드 한 장이 곧 "이 레시피 전체"라서 다른 사람에게 주거나 다른 레시피와 비교하기도 쉽다.

## 자세히
(scikit-learn 「Pipelines and composite estimators」를 직접 읽고 정리, 수치는 직접 시뮬레이션)
- **규칙**: 마지막 단계를 제외한 모든 추정기는 변환기(`transform` 보유)여야 하고 마지막은 분류기·회귀기든 변환기든 무엇이든 된다.
- **세 가지 이점(문서)**: ① **편의·캡슐화**: `fit`·`predict`를 한 번만 호출 ② **공동 매개변수 선택**: 파이프라인 내 모든 추정기의 매개변수를 한꺼번에 그리드 서치 ③ **안전**: "같은 표본으로 변환기와 예측기를 모두 학습하게 해서, 교차 검증에서 테스트 데이터의 통계가 학습 모델로 새는 것을 막는다."
- **만들기**: `Pipeline([('reduce_dim', PCA()), ('clf', SVC())])`처럼 (이름, 추정기) 쌍. 이름을 자동으로 붙이는 `make_pipeline(PCA(), SVC())`는 `pca`, `svc`로 이름이 붙는다. 단계는 `pipe[0]`, `pipe['reduce_dim']`, `pipe.named_steps.reduce_dim`으로 접근.
- **중첩 매개변수**: `<단계>__<매개변수>`. `pipe.set_params(clf__C=10)`, `GridSearchCV(pipe, param_grid=dict(reduce_dim__n_components=[2,5,10], clf__C=[0.1,10,100]))`. 단계 자체를 바꾸거나 `'passthrough'`로 건너뛸 수도 있다.
- **캐싱**: `Pipeline(estimators, memory=cachedir)`이면 변환기를 `fit` 후 캐시해 그리드 서치에서 반복 학습을 피한다(마지막 단계는 캐시 안 됨). 부작용: 변환기를 복제하므로 원본 인스턴스는 검사할 수 없고 `named_steps`로 본다.
- **ColumnTransformer(이질적 데이터)**: 문서는 전처리를 pandas로 미리 하지 말고 파이프라인 안에 넣어야 하는 이유를 둘 든다. ① 테스트 데이터 통계가 전처리기에 들어가면 교차 검증 점수가 신뢰할 수 없다(데이터 누수) ② 전처리기 매개변수를 탐색에 포함하고 싶을 수 있다. `ColumnTransformer`는 열마다 다른 변환(숫자는 스케일링, 범주는 원-핫, 텍스트는 CountVectorizer)을 누수 없이 적용한다. `remainder='drop'`(기본)/`'passthrough'`, `make_column_selector`로 열을 자료형·이름 패턴으로 선택.
- **직접 시뮬레이션(누수의 크기)**: 표본 60, 잡음 특징 2,000개, 라벨 무작위. 전체 데이터로 상위 20개 특징을 고른 뒤 5겹 교차 검증하면 정확도 **0.917**(착시). 폴드마다 학습 부분에서만 선택하는 **파이프라인식**은 **0.517**(우연 수준). 파이프라인은 "특징 선택·스케일링을 폴드 안에서 다시 수행"하는 구조를 강제한다.
- **AI 실무**: 임베딩 → 스케일링 → 분류기, 또는 텍스트 정제 → TF-IDF → 선형 모델 전체를 한 파이프라인으로 저장(joblib)해 배포하면 학습·추론 전처리가 어긋나는 사고를 줄인다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    X["원본 데이터"] --> S["스케일러"]
    S --> P["PCA"]
    P --> C["분류기"]
    C --> Y["예측"]
    subgraph PIPE["Pipeline 하나의 객체"]
    S
    P
    C
    end
```

```mermaid
flowchart TB
    CV["교차 검증 폴드"] --> TR["학습 부분: 전처리 fit + 모델 fit"]
    CV --> VA["검증 부분: 전처리 transform만 + 예측"]
    TR --> OK["누수 없음"]
    X2["파이프라인 밖에서 전체 fit"] --> LK["테스트 통계가 새어 들어감<br/>점수 착시 0.917"]
```

## 예시
- `make_pipeline(StandardScaler(), LogisticRegression())`을 `cross_val_score`에 넣으면 폴드마다 스케일러가 학습 부분의 평균·표준편차로만 fit된다.
- 표 데이터: `ColumnTransformer`로 숫자 열은 `StandardScaler`, 범주 열은 `OneHotEncoder`, 텍스트 열은 `TfidfVectorizer`를 적용하고 그 뒤에 모델을 붙여 하나의 파이프라인으로 튜닝한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 수동 전처리 후 모델 학습 | 전체 데이터로 fit하기 쉬워 누수 위험 |
| [거리 기반 모델과 스케일링](#distance-based-model-scaling) | 스케일러 선택. 파이프라인은 그 적용 방식 |
| ColumnTransformer | 열별 변환. 파이프라인의 한 단계로 사용 |
| [텍스트 데이터의 메타데이터 누수](#metadata-leakage-in-text-data) | 데이터 자체에 숨은 단서. 파이프라인은 전처리 누수만 막음 |

## 더 읽을거리
- [scikit-learn: Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html) — 파이프라인, 캐싱, ColumnTransformer
