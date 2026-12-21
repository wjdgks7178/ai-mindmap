# 전처리 누수

> 정규화·결측 채움·스케일링 같은 전처리를 전체 데이터(시험 구간 포함)로 계산한 뒤 분할하면, 시험 정보가 훈련으로 새어 점수가 부풀려진다. 시계열에서는 "미래의 통계"를 과거에 쓰는 형태가 된다.

## 쉽게 말하면
시험 문제 전체의 평균 점수를 알고 난 뒤에 "이 정도면 평균이니까 이렇게 풀자"고 전략을 짜면 반칙이다. 전처리의 평균·표준편차에 시험 데이터가 섞이면 같은 일이 벌어진다.

## 자세히
(scikit-learn "Common pitfalls and recommended practices" 기준)
- **데이터 누수**: 예측 시점에 알 수 없는 정보를 모델 구축에 쓰는 것. 성능 추정이 부풀려지고 진짜 새 데이터에서는 나빠진다. 핵심 규칙은 **테스트 데이터에 절대 `fit`을 호출하지 않는다**. 변환은 훈련 부분에서만 학습하고 동일한 변환을 양쪽에 적용한다.
- 문서 예시는 특징 선택이지만 `StandardScaler`, `SimpleImputer`, `PCA` 등 거의 모든 변환기에 적용되는 위험이라고 한다.
- **시계열에서의 의미(해석)**: 전체 시계열 평균·표준편차로 표준화하면 훈련 구간 값에 미래 수준 정보가 섞인다. 이동 평균을 양쪽 창으로 계산(중심 이동평균)하거나 결측을 전체 평균·양방향 보간으로 채우는 것도 같다. 올바른 방법은 훈련 구간의 통계만 쓰고 시험 구간에는 그 값으로 변환만 적용(`transform`)하며, 결측은 과거 값으로만 채우는(forward fill) 것이다.
- **Pipeline**: 전처리와 모델을 `make_pipeline`으로 묶으면 `fit`이 훈련 데이터에만 적용되고, 교차검증과 하이퍼파라미터 탐색 안에서도 누수가 자동으로 막힌다.
- **직접 확인한 실험**(문서 코드 그대로 재현): 신호가 전혀 없는 무작위 특징 10,000개·무작위 라벨 200개로, 분할 **전에** 특징 25개를 고르면 정확도 0.76, 분할 **후** 훈련 데이터로만 고르면 0.50(우연 수준). 같은 누수 구조가 스케일러·결측 채움에도 생긴다.
- 시계열 분할에서는 `TimeSeriesSplit`과 `Pipeline`을 같이 쓰는 것이 안전하다([TimeSeriesSplit](#timeseriessplit-sklearn)).

## 그림으로 보기
```mermaid
flowchart LR
    A["전체 데이터"] --> B["전체 평균으로 표준화"]
    B --> C["분할"]
    C --> D["점수 부풀림"]
```
```mermaid
flowchart TD
    S["먼저 분할"] --> F["훈련에만 fit"]
    F --> T["시험에는 transform만"]
    T --> H["정직한 점수"]
```

## 예시
```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
pipe = make_pipeline(StandardScaler(), Ridge())
scores = cross_val_score(pipe, X, y, cv=TimeSeriesSplit(5))
```
스케일러가 매 폴드의 훈련 구간으로만 학습된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전처리 누수 | 변환 통계에 시험 정보 |
| [특징 선택 누수](#feature-selection-leakage-future) | 선택 단계에 시험 라벨 |
| [래그 특징 누수](#lag-feature-leakage) | 경계의 겹침 |
| [gap](#split-gap-leakage) | 경계 완충 |

## 더 읽을거리
- [scikit-learn: Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) — 전처리 누수 예시와 Pipeline.
