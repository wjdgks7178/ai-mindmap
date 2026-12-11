# 다항 회귀

> 다항 회귀(polynomial regression)는 **x, x², x³ 같은 다항 특성을 새로 만들어 넣고 선형 회귀를 적용해 곡선을 맞추는 방법**이다. 곡선처럼 보여도 계수에 대해서는 여전히 선형 모델이다.

## 쉽게 말하면
직선 자만 있어도 자를 여러 개 이어 붙이듯 "x, x제곱, x세제곱"이라는 재료를 더 준비해 두면 곡선 모양을 만들 수 있다. 모델은 각 재료를 얼마나 섞을지(계수)만 고르면 되므로 계산은 똑같이 쉽다.

## 자세히
(scikit-learn 사용자 가이드 §1.1.16 직접 읽음, 아래 수치는 이 환경에서 직접 돌려 확인함, 2026-12-11.)
- **원리**: 2차원 데이터에서 평면 `w0 + w1x1 + w2x2` 대신 `w0 + w1x1 + w2x2 + w3x1x2 + w4x1² + w5x2²`로 포물면을 맞추고 싶다면, 새 특성 `z=[x1, x2, x1x2, x1², x2²]`를 만들면 이것이 **z에 대해 선형**이다. 같은 선형 모델 기법으로 풀 수 있다.
- **`PolynomialFeatures`**: `X=[[0,1],[2,3],[4,5]]`에 `degree=2`를 적용하면 열이 `[1, x1, x2, x1², x1x2, x2²]`가 된다(문서 예: 첫 행 `[1,0,1,0,0,1]`, 둘째 행 `[1,2,3,4,6,9]`).
- **파이프라인**: `Pipeline([('poly', PolynomialFeatures(degree=3)), ('linear', LinearRegression(fit_intercept=False))])`. 문서 예에서 `y = 3 − 2x + x² − x³`인 데이터에 맞추자 `coef_`가 `[3, −2, 1, −1]`로 정확히 복원됐다(`PolynomialFeatures`가 상수 열을 포함하므로 `fit_intercept=False`).
- **`interaction_only=True`**: 한 특성의 거듭제곱은 빼고 서로 다른 특성의 곱만 만든다. 불리언 특성은 `x^n = x`라 거듭제곱이 무의미하고 곱 `xixj`가 "둘 다 참"을 뜻한다. 이 방식으로 선형 분류기가 XOR 문제를 풀 수 있다고 문서가 설명한다.
- **직접 확인(실험)**: `y = x² + 노이즈`, 학습 20점·시험 20점. 1차는 시험 R² −0.02(전혀 못 맞춤), 2차는 0.973, 3차 0.972, **12차는 학습 R² 0.982로 오르지만 시험 R² 0.953으로 하락**(과적합). 범위 밖 x=4(정답 16)에서 2차는 16.5, **12차는 −773**으로 폭주했다.
- **실무 요령**: 차수는 교차 검증으로 고르고 낮게 시작한다. 차수가 높으면 특성 크기가 폭발하므로 [표준화](#standardize-before-linear)와 릿지 같은 정규화를 함께 쓴다. 범위 밖 예측(외삽)에는 쓰지 않는다(일반 지식과 위 실험).

## 그림으로 보기
```mermaid
flowchart LR
  X["원래 특성 x"] --> P["다항 특성 생성<br/>x, x², x³"]
  P --> L["선형 회귀"]
  L --> C["곡선 예측"]
```
```mermaid
flowchart TD
  D1["차수 낮음"] --> U["과소적합: 곡선 못 맞춤"]
  D2["적당한 차수"] --> G["좋은 일반화"]
  D3["차수 높음"] --> O["과적합·외삽 폭주"]
```

## 예시
```python
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
model = make_pipeline(PolynomialFeatures(degree=2, include_bias=False), LinearRegression())
model.fit(X_train, y_train)
```
- 광고비와 매출의 수확 체감 관계(처음엔 효과 크고 갈수록 둔화)를 2차 곡선으로 근사.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 다항 회귀 | 특성 확장 + 선형 회귀. 계수에 대해 선형 |
| 비선형 회귀(신경망 등) | 파라미터에 대해 비선형 |
| [OLS](#ordinary-least-squares) | 다항 회귀가 내부에서 쓰는 해법 |
| 스플라인 | 구간별 다항식으로 과적합·외삽 문제를 완화 |

## 더 읽을거리
- [scikit-learn: Polynomial regression](https://scikit-learn.org/stable/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions) — `PolynomialFeatures`·파이프라인 예, 직접 읽음.
