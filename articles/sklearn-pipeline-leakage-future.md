# 파이프라인으로 누수 막기

> scikit-learn의 `Pipeline`(`make_pipeline`)은 전처리·특징 선택·모델을 한 묶음으로 만들어, `fit`이 훈련 데이터에만 적용되고 시험 데이터는 변환·예측에만 쓰이게 강제한다. 교차검증과 하이퍼파라미터 탐색 안에서도 누수가 자동으로 막힌다.

## 쉽게 말하면
공장 조립 라인처럼 "스케일링 → 특징 선택 → 모델"을 한 줄로 이어 두고, 교차검증이 폴드마다 이 라인을 통째로 새로 돌린다. 사람이 중간에 전체 데이터를 만지작거릴 틈이 없어서 실수가 줄어든다.

## 자세히
(scikit-learn "Common pitfalls" 기준 + 직접 실험)
- 문서의 권고: 분할을 **먼저** 하고, 변환기의 `fit`/`fit_transform`은 훈련 데이터에만, 시험에는 `transform`만. **Pipeline을 쓰면** 교차검증과 하이퍼파라미터 탐색에서도 누수가 자동으로 방지된다.
- 문서 예시(무작위 데이터, 라벨과 무관): 특징 25개를 전체 데이터로 먼저 고르면 정확도 0.76, 분할 후 훈련으로만 고르면 0.5. `make_pipeline(SelectKBest(k=25), HistGradientBoostingClassifier(...))`를 `cross_val_score`에 넣으면 평균 0.43±0.05로 우연 수준이 정직하게 나온다(직접 재현, [특징 선택 누수](#feature-selection-leakage-future)).
- **코드**:
  ```python
  from sklearn.pipeline import make_pipeline
  from sklearn.preprocessing import StandardScaler
  from sklearn.linear_model import Ridge
  from sklearn.model_selection import TimeSeriesSplit, cross_val_score
  pipe = make_pipeline(StandardScaler(), Ridge())
  scores = cross_val_score(pipe, X, y, cv=TimeSeriesSplit(5))
  ```
- **정직한 한계(직접 실험)**: 추세 있는 특징을 `StandardScaler`로 **전체에 먼저** 변환한 뒤 선형 릿지로 `TimeSeriesSplit` 교차검증한 MSE는 0.2595, 파이프라인으로 폴드마다 변환한 MSE는 0.2590으로 거의 같았다. 스케일링은 선형 모델에서 거의 정보를 새게 하지 않는다. 누수의 크기는 변환의 종류(라벨을 쓰는 선택은 치명적, 단순 스케일링은 경미)와 모델에 달려 있다. 그래도 습관적으로 파이프라인을 쓰면 위험한 경우를 한꺼번에 막는다.
- **시계열 주의**: 파이프라인은 전처리 누수를 막지만 **래그 특징 자체의 누수**나 **분할의 시간 순서**는 막지 못한다([래그 특징 누수](#lag-feature-leakage), [셔플 금지](#no-shuffle-rule)).

## 그림으로 보기
```mermaid
flowchart LR
    T["훈련 폴드"] --> P["파이프라인 fit: 스케일러+선택+모델"]
    V["검증 폴드"] --> X["transform → predict"]
    P --> X
```
```mermaid
flowchart TD
    W["수동: 전체 변환 후 분할"] --> L["누수 위험"]
    R["파이프라인: 폴드 안에서 fit"] --> S["안전"]
```

## 예시
하이퍼파라미터 탐색도 `GridSearchCV(pipe, grid, cv=TimeSeriesSplit(5))`로 파이프라인째 넣는다. 각 폴드의 훈련 구간으로만 스케일러·선택기·모델이 학습된다.

## 헷갈리는 것과 비교
| 개념 | 막아 주는 것 | 못 막는 것 |
|---|---|---|
| Pipeline | 전처리·선택의 fit 누수 | 특징 자체의 미래 정보 |
| TimeSeriesSplit | 시간 순서 위반 | 전처리 누수 |
| [gap](#split-gap-leakage) | 경계 겹침 | 전처리 누수 |
| [전처리 누수](#preprocessing-leakage-future) | 개념 설명 | — |

## 더 읽을거리
- [scikit-learn: Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) — Pipeline 권고와 0.76 vs 0.5 예시.
