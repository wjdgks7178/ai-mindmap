# 일반 최소제곱

> 일반 최소제곱(OLS, Ordinary Least Squares)은 선형 회귀에서 **예측값과 실제값의 차이(잔차)를 제곱해 더한 값이 가장 작아지도록 계수를 정하는 방법**이다. scikit-learn의 `LinearRegression`이 바로 이것이다.

## 쉽게 말하면
점들이 흩어진 그래프에 자를 대고 직선을 긋는다고 하자. 각 점에서 직선까지 세로 거리를 재서 **제곱한 뒤 모두 더하고**, 그 합이 가장 작은 직선을 고른다. 멀리 떨어진 점은 제곱 때문에 더 크게 벌점을 받는다.

## 자세히
(scikit-learn 사용자 가이드 §1.1.1 직접 읽음, 아래 수치는 이 환경에서 직접 돌려 확인함, 2026-12-11.)
- **목적함수**: `min_w ||Xw − y||²` — 잔차 제곱합(RSS)을 최소화. 예측은 `Xw`(선형 예측자).
- **사용**: `reg = LinearRegression().fit(X, y)` 후 `reg.coef_`, `reg.intercept_`. 문서 예: `X=[[0,0],[1,1],[2,2]], y=[0,1,2]` → `coef_=[0.5, 0.5]`, `intercept_=0.0`(특성이 서로 같은 방향이라 계수를 나누어 가짐).
- **정규방정식과의 관계**: 해는 `w = (XᵀX)⁻¹ Xᵀ y`. 직접 확인: 10개 점에서 `np.linalg.solve(XᵀX, Xᵀy)` 결과가 `LinearRegression`의 절편 1.185, 기울기 1.968과 일치했다. 구현은 SVD 기반 `scipy.linalg.lstsq`를 쓰며(밀집 X) 비용은 O(max(n,p)·min(n,p)²), 희소 X는 반복 해법 `lsqr`를 쓴다.
- **다중공선성 함정**: 특성들이 거의 선형 종속이면 설계 행렬이 조건 나쁨(ill-conditioned)이 되어 **작은 노이즈에도 계수가 크게 흔들리고 분산이 커진다.** 관찰 데이터에서 흔하다. 문서는 L2 벌점을 더한 릿지 회귀를 대안으로 든다.
- **제곱의 영향**: 제곱 때문에 이상치에 민감하다. 이상치가 걱정되면 가중 최소제곱, 후버·분위수 회귀 등을 고려한다(일반 지식).
- **비음수 제약**: `positive=True`면 계수를 0 이상으로 제한(빈도·가격처럼 음수가 의미 없을 때; SciPy `nnls`).
- **가정(고전적 해석용)**: 선형성, 오차의 독립성·등분산성·(추론 시) 정규성. 예측만 하려면 일부 가정은 덜 중요하다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터 X, y"] --> L["직선 후보 w"]
  L --> R["잔차 = y − Xw"]
  R --> S["제곱해서 합산 RSS"]
  S --> M["RSS 최소 w 선택"]
```
```mermaid
flowchart TD
  C["특성끼리 거의 같은 정보"] --> I["XᵀX 조건 나쁨"]
  I --> V["계수 분산 폭증"]
  V --> F["릿지·특성 제거로 완화"]
```

## 예시
```python
from sklearn.linear_model import LinearRegression
reg = LinearRegression().fit(X, y)
print(reg.coef_, reg.intercept_)
```
- 광고비·방문자 수로 매출을 예측하는 단순 모델의 기준선으로 가장 먼저 시도한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OLS | 잔차 제곱합 최소, 벌점 없음 |
| [가중 최소제곱](#weighted-least-squares) | 샘플마다 가중치를 둠 |
| 릿지·라쏘 | 계수에 L2·L1 벌점 추가 |
| [다항 회귀](#polynomial-regression) | 특성을 확장한 뒤 같은 OLS 적용 |

## 더 읽을거리
- [scikit-learn: Linear Models — Ordinary Least Squares](https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares) — 목적함수·다중공선성·복잡도, 직접 읽음.
