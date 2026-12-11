# 선형 모델 전 표준화

> 표준화(standardization)는 각 특성에서 평균을 빼고 표준편차로 나눠 **평균 0, 분산 1로 척도를 맞추는** 전처리다. scikit-learn 문서는 선형 모델을 학습하기 전에 `X`를 표준화하는 것을 **좋은 관행**이라고 안내한다.

## 쉽게 말하면
키(cm)와 연봉(원)을 같은 저울에 올리면 연봉 숫자가 너무 커서 저울이 연봉만 본다. 둘을 "평균에서 얼마나 떨어졌는가"라는 같은 눈금으로 바꿔 주면, 모델이 숫자 크기가 아니라 실제 정보를 보고 판단한다.

## 자세히
(scikit-learn 사용자 가이드 "Preprocessing → Standardization" 직접 읽음, 아래 수치는 이 환경에서 직접 돌려 확인함, 2026-12-11.)
- **왜 필요한가(문서)**: 많은 추정기가 "평균 0·단위 분산에 가까운 데이터"를 가정한다. 목적함수는 특성이 0 근처에 있거나 분산이 비슷하다고 보는 경우가 많고(예: SVM의 RBF 커널, 선형 모델의 **L1·L2 규제항**), 분산이 다른 특성보다 **수십~수천 배 큰 특성**은 목적함수를 지배해 다른 특성에서 배우지 못하게 만든다.
- **OLS는 영향이 작다**: 규제 없는 [OLS](#ordinary-least-squares)는 척도를 바꿔도 예측이 같다(계수 값만 변한다). 직접 확인: 두 특성 `a`(표준편차 1)·`b`(표준편차 1000)가 y에 비슷한 기여를 하도록 만든 데이터에서 원시 척도 계수는 `[3.00, 0.003]`, 표준화 후 `[3.04, 2.81]`로 해석 가능한 크기가 됐다.
- **규제와 만나면 중요**: 릿지(L2)에서 원시 척도로 `alpha=1000`을 쓰면 계수가 `[1.02, 0.0030]` — **작은 척도 특성 a만 크게 줄고 큰 척도 특성 b는 거의 안 줄었다.** 표준화 후에는 `[1.02, 0.94]`로 **두 특성이 비슷하게 줄었다.** 같은 규제 강도가 특성마다 다르게 작동하는 것을 막는다. 경사하강법 기반 학습(SGD)에서도 척도가 비슷하면 수렴이 안정적이다(일반 지식).
- **`StandardScaler`**: 학습 데이터에서 평균·표준편차를 배우고 같은 변환을 시험 데이터에 적용한다(`scaler.mean_`, `scale_`). 문서 예: 평균 `[1, 0, 0.33]`, 척도 `[0.81, 0.81, 1.24]`.
- **데이터 누수 방지**: `make_pipeline(StandardScaler(), LogisticRegression())`처럼 **파이프라인 안에** 넣으면 `fit` 때 학습 데이터로만 통계를 배우고 `score`·`predict` 때는 같은 변환만 적용한다. 전체 데이터로 먼저 표준화하면 시험 정보가 새어 들어간다.
- **예외**: 희소 행렬은 평균 빼기가 희소성을 깨므로 `with_mean=False`나 `MaxAbsScaler`를 쓴다. 이상치가 많으면 `RobustScaler`가 낫다. 다항 특성은 값이 폭발하므로 표준화 효과가 크다([다항 회귀](#polynomial-regression)). 결정트리·랜덤포레스트는 척도에 둔감해 불필요(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
  T["학습 데이터"] --> F["평균·표준편차 학습"]
  F --> S["학습 변환"]
  F --> V["시험 데이터에 같은 변환"]
  S --> M["선형 모델 학습"]
  V --> P["예측·평가"]
```
```mermaid
flowchart TD
  R["원시 척도"] --> A["큰 척도 특성이 규제·학습을 좌우"]
  Z["표준화"] --> B["특성이 같은 눈금에서 경쟁"]
```

## 예시
```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
model = make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(X_train, y_train)
```
- 집값 예측에서 면적(㎡)·건축연도·주변 매장 수를 함께 쓰면 표준화 후 릿지의 계수를 서로 비교하기 쉬워진다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 표준화 | 평균 0·표준편차 1 (분포 모양은 안 바꿈) |
| 정규화(min-max) | 최솟값·최댓값을 0~1로 맞춤 |
| `RobustScaler` | 중앙값·사분위 범위 기반, 이상치에 강함 |
| 로그 변환 | 분포 모양(치우침)을 바꿈 |

## 더 읽을거리
- [scikit-learn: Preprocessing — Standardization](https://scikit-learn.org/stable/modules/preprocessing.html) — 이유·StandardScaler·파이프라인, 직접 읽음.
- [scikit-learn: Linear Models](https://scikit-learn.org/stable/modules/linear_model.html) — "표준화하는 것이 좋은 관행" 안내, 직접 읽음.
