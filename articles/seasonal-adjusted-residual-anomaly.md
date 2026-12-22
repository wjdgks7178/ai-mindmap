# 계절 조정 잔차 이상 탐지

> 시계열에서 추세와 계절 성분을 빼고 남은 **잔차**에 이상 탐지(Z-점수·MAD 등)를 적용하는 방법. 정상적인 주기 변동을 이상으로 오인하지 않게 맥락(계절)을 먼저 제거한다.

## 쉽게 말하면
아이스크림 매출이 여름에 오르는 건 이상이 아니다. 계절 효과를 걷어 내고 "예상보다 얼마나 더/덜 팔렸나"만 보면, 진짜 튄 날만 남는다.

## 자세히
- **아이디어**: [맥락 이상](#contextual-vs-behavioral-attributes)에서 시간이 맥락 속성이므로, 시간에 따른 예상 패턴(추세+계절)을 모델로 만들고 관측−예상 = 잔차로 비교한다(해석).
- **절차**: ① STL 등으로 분해 ② 잔차 계산 ③ 잔차에 [수정 Z-점수](#modified-z-score-mad)·[Grubbs](#grubbs-test)·임계값 적용 ④ 큰 잔차를 이상으로 표시.
- **이점**: 계절 때문에 생기는 오탐을 줄인다. 잔차가 대략 정규일 때 Z-점수·정식 검정의 가정(NIST: 대략 정규)에 가까워진다.
- **주의**: 이상 구간이 분해에 섞이면 추세·계절 추정이 왜곡될 수 있다(견고한 분해 사용). 잔차에 자기상관이 남아 있으면 [Ljung-Box](#ljung-box-test-arima)로 확인.

## 그림으로 보기
```mermaid
flowchart LR
    Y["시계열"] --> D["추세+계절 분해"] --> R["잔차"] --> Z["이상 점수 임계값"] --> A["이상 시점"]
```
```mermaid
flowchart TD
    A["원 시계열: 계절 때문에 오탐"] --> B["잔차: 정상 변동 제거"]
```

## 예시
```python
from statsmodels.tsa.seasonal import STL
res = STL(y, period=24, robust=True).fit()
r = res.resid; med = r.median(); mad = (r - med).abs().median()
anom = r[(0.6745 * (r - med) / mad).abs() > 3.5]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 잔차 이상 탐지 | 정상 패턴을 뺀 뒤 탐지 |
| 원 시계열 Z-점수 | 계절을 이상으로 오인 |
| [이동 창 Z-점수](#rolling-window-zscore) | 최근 구간 기준으로 갱신 |

## 더 읽을거리
- [Anomaly Detection: A Survey (Chandola 등, 2009)](https://arindam.cs.illinois.edu/papers/09/anomaly.pdf) — 시계열 맥락 이상.
- [NIST Handbook Detection of Outliers](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm) — 정규성 가정과 수정 Z-점수.
