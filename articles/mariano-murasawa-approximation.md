# 마리아노-무라사와 근사

> 분기 GDP 성장률을 **직접 관측되지 않는 월별 성장률의 가중합(1·2·3·2·1)** 으로 표현해, 분기 변수와 월 변수를 한 모형에 섞어 쓰게 하는 근사. 혼합 빈도 동적 요인 모형의 핵심 장치다.

## 쉽게 말하면
분기 성적표(분기 성장률)가 있는데 월별 성적은 없다. 분기 성적이 "숨은 월별 성적들을 특정 비율로 섞은 값"이라고 가정하면, 월별로 매달 들어오는 다른 지표(고용·생산)와 같은 방에서 계산할 수 있다.

## 자세히
ECB 워킹페이퍼 1564(Bańbura 외, "Now-casting and the real-time data flow")와 statsmodels 문서를 직접 읽었다.
- **아이디어**: 분기 GDP **수준**을 3개의 잠재 월별 수준의 기하평균으로 근사하면, 분기 성장률이 잠재 월별 성장률들의 선형 결합이 된다(검색 요약). 분기 변수는 **세 번째 달에만 관측되고 나머지 달은 결측**으로 취급한다(statsmodels).
- **가중치**: 논문은 로그 차분한 흐름 변수에 Mariano & Murasawa(2003) 근사를 쓴다. k=3(월→분기)일 때 가중치는 i=0,1,2에서 i+1(1,2,3), i=3,4에서 2k−i−1(2,1)로 **1, 2, 3, 2, 1**이며 그 외는 0이다. 즉 분기 성장률이 현재와 지난 4개월의 월 성장률에 이 비율로 걸린다.
- **statsmodels `DynamicFactorMQ`**: 관측 y_t = Λf_t + ε_t, 요인 f_t는 VAR(p). 분기 성장률은 "미관측 월별 성장률의 특정 가중평균으로 근사"되고 상태공간식에서 이를 명시적으로 모형화한다. 월 데이터는 한 세트(`k_endog_monthly`) 또는 월·분기 분리 입력(`endog_quarterly`)으로 준다. `idiosyncratic_ar1=True`(기본)이면 각 계열의 고유 오차가 AR(1), `standardize`로 표준화, 기본 `fit`은 대규모 패널에 적합한 EM 알고리즘이다. 이 페이지는 기하평균과 1·2·3·2·1 가중치를 직접 적지는 않는다.
- **연결**: 분기 변수를 월 모형에 넣으면 새 월별 지표가 들어올 때마다 분기 GDP 현재 추정(nowcast)을 갱신할 수 있다([뉴스 분해](#nowcast-news-decomposition)).
- **한계**: 기하평균 근사와 선형화는 근사다. 인용 연도 표기가 문헌마다 2003·2010·2011로 다르므로 인용 전 원 논문을 확인한다(검색 요약).

## 그림으로 보기
```mermaid
flowchart LR
  M["잠재 월 성장률<br/>g(t), g(t-1), … g(t-4)"] --> W["가중합<br/>1·2·3·2·1"]
  W --> Q["분기 GDP 성장률"]
```

```mermaid
flowchart TB
  Y["월 지표: 고용·생산·소비"] --> F["공통 요인 f_t"]
  Q["분기 GDP: 3번째 달에만 관측"] --> F
  F --> N["현재 분기 GDP 추정"]
```

## 예시
```python
import statsmodels.api as sm
mod = sm.tsa.DynamicFactorMQ(endog_m, endog_quarterly=gdp_q, factors=1, factor_orders=2)
res = mod.fit(disp=10)          # EM 추정
res.forecast(steps=3)           # 분기 성장률 포함 예측
```
(`DynamicFactorMQ` 사용법은 statsmodels 문서와 Chad Fulton 노트북 기준이며 이 글에서 실행하지는 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평균(단순 3개월) | 수준에서 쓰는 평균. 성장률에는 1·2·3·2·1 가중 |
| 브리지 방정식 | 월 지표를 분기로 집계해 회귀. 이 근사는 월 단위 상태공간 |
| [동적 요인 모형](#dynamic-factor-model) | 이 근사를 쓰는 모형 틀 |
| [뉴스 분해](#nowcast-news-decomposition) | 갱신 원인을 지표별로 나눔 |

## 더 읽을거리
- [Now-casting and the real-time data flow (ECB WP 1564)](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1564.pdf) — PDF 직접 읽음.
- [DynamicFactorMQ (statsmodels)](https://www.statsmodels.org/dev/generated/statsmodels.tsa.statespace.dynamic_factor_mq.DynamicFactorMQ.html) — 직접 읽음.
- [Large dynamic factor models, forecasting, and nowcasting (Chad Fulton)](http://www.chadfulton.com/topics/statespace_large_dynamic_factor_models.html) — 직접 읽음.
