# MIA (결측을 분기에 포함하기)

> Missing Incorporated in Attributes. 결정 트리가 분기 기준을 고를 때 **결측값을 어느 쪽 가지로 보낼지를 학습의 일부로 포함**하는 방식이다. 값을 채우지 않아도 되고, 결측 자체가 예측에 쓸모 있는 경우(정보성 결측)도 잡아낸다.

## 쉽게 말하면
면접관이 "경력 5년 이상이면 오른쪽 줄, 아니면 왼쪽 줄"로 사람을 나눈다고 하자. 경력란을 비운 사람은 어디에 세울까? 임의로 채우지 않고, 지금까지 결과가 가장 좋았던 줄(또는 "비운 사람만 따로 한 줄")에 세우는 것이 MIA다.

## 자세히
- **출처**: Twala, Jones & Hand(2008), *Good methods for coping with missing data in decision trees*, Pattern Recognition Letters. 결측을 하나의 범주로 보는 방식을 연속·범주 변수 모두에 일반화한 것이다. 저자들은 다양한 데이터와 결측 양·유형에서 일관되게 좋은 성능을 보고했다(논문 본문은 접근이 막혀 초록·2차 설명 기준).
- **분기 후보 3가지**(Josse 외, arXiv 1902.06931 설명): 각 분기 후보 (변수 j, 기준 z)마다 ① 결측을 "z 초과"쪽으로, ② 결측을 "z 이하"쪽으로, ③ 관측값과 결측을 분리 — 세 분할의 오차를 비교해 가장 좋은 것을 고른다.
- **결과**: 분기 위치가 결측 정보에 따라 달라지므로, 결측이 목표와 관련되어 있어도(정보성) 학습할 수 있다. 이 논문은 MIA를 "비정보성·정보성 결측 모두 다룬다"는 이유로 권장하며, 근거는 이론이 아니라 Kapelner & Bleich(2015) 등의 **경험적 성능**이다.
- **실제 구현**: scikit-learn의 `HistGradientBoosting*`는 학습 중 각 분기에서 결측 샘플을 왼쪽/오른쪽 중 **이득이 큰 쪽**으로 보내도록 배우고, 예측 때 그 방향을 따른다. 학습에서 결측을 본 적 없는 변수라면 예측 시 결측은 샘플이 더 많은 자식 노드로 간다. 결측 여부만으로 갈라지는 예도 문서에 있다(`X=[0,nan,1,2,nan]`, y=[0,1,0,0,1]).
- **주의(제안)**: 라이브러리마다 규칙이 조금씩 다르니 문서를 확인한다. 선형 모형·신경망에는 그대로 못 쓰고 대체나 지시자가 필요하다.

## 그림으로 보기
```mermaid
flowchart TD
  N["분기: 소득 > z ?"] --> A["왼쪽: 소득 ≤ z"]
  N --> B["오른쪽: 소득 > z"]
  M["결측"] -.->|"학습에서 이득이 큰 쪽으로"| A
  M -.-> B
```
```mermaid
flowchart LR
  S["분기 후보 3가지"] --> S1["결측 + 오른쪽"]
  S --> S2["결측 + 왼쪽"]
  S --> S3["결측만 따로"]
  S1 --> E["오차 비교"]
  S2 --> E
  S3 --> E
  E --> P["최선 선택"]
```

## 예시
```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
X = np.array([0, np.nan, 1, 2, np.nan]).reshape(-1, 1)
y = [0, 1, 0, 0, 1]   # 결측이면 1: 결측 자체가 신호
m = HistGradientBoostingClassifier(min_samples_leaf=1, max_depth=2,
        learning_rate=1, max_iter=1).fit(X, y)
print(m.predict(X))   # [0 1 0 0 1]
```
- 대출 심사에서 "소득 미기재"가 연체와 관련되면 대체 없이 트리가 그 신호를 쓴다.
- 교육 활용: 평균 대체 + 선형 모형과 NaN 지원 트리의 성능을 비교하게 한다.

## 헷갈리는 것과 비교
| 방법 | 차이 |
|---|---|
| MIA | 결측 방향을 분기 선택에 포함 |
| 대리 분기(CART surrogate split) | 다른 변수로 분기를 흉내 내서 결측 샘플을 보냄 |
| 대체 후 트리 | 값을 먼저 채워 신호 손실 가능 |
| [지시자 방법](#indicator-method-bias) | 열을 추가하는 방식, 선형 모형에서 편향 위험 |
| [예측 목적 결측 처리](#imputation-for-prediction) | MIA를 권장하는 맥락 |

## 더 읽을거리
- [On the consistency of supervised learning with missing values (arXiv)](https://arxiv.org/html/1902.06931v5) — MIA의 세 분할 설명과 권장 이유.
- [scikit-learn 앙상블 문서](https://scikit-learn.org/stable/modules/ensemble.html) — HistGradientBoosting의 결측 지원.
- [Twala 외 2008 초록](https://www.sciencedirect.com/science/article/abs/pii/S0167865508000305) — 원 논문 페이지(본문 미열람).
