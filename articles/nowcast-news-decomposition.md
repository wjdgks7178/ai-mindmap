# 뉴스 분해 (nowcast news decomposition)

> 새 통계가 나올 때마다 바뀌는 현재 분기 GDP 추정(나우캐스트)을 **"새 발표가 모형 예상과 얼마나 달랐나(뉴스)"의 가중합**으로 나누어, 어느 지표가 추정을 얼마나 움직였는지 보는 방법(Bańbura & Modugno 2014).

## 쉽게 말하면
일기예보가 "내일 비 확률 40%→60%"로 바뀌었을 때 "어느 관측소의 새 자료가 20%포인트 중 몇 포인트를 올렸나"를 막대로 쪼개 보여 주는 것이다. 발표 자체가 아니라 **예상과 달랐던 부분**만이 추정을 움직인다.

## 자세히
ECB 워킹페이퍼 1564와 Chad Fulton의 statsmodels 노트북을 직접 읽었다.
- **프레임**: 나우캐스트는 하나의 예측이 아니라 **데이터 발표의 흐름을 실시간으로 읽는 틀**이다. 새 데이터가 나올 때마다 현재 분기 성장률 추정을 갱신하고, 같은 상태공간 모형이 모든 추적 지표의 예측도 만든다.
- **뉴스의 정의**: 새 발표 y와 이전 정보 Ω_v 하에서의 모형 예측 E[y|Ω_v]의 차이 A = y − E[y|Ω_v]. 이 "예상 밖" 부분이 뉴스다. **발표 자체가 아니라 뉴스가 나우캐스트를 수정한다**. 발표가 정확히 예측대로라면 "뉴스 없음"이라 나우캐스트는 바뀌지 않는다.
- **수정량**: 새·옛 나우캐스트의 차이는 E[y | A] = E[yAᵀ] (E[AAᵀ])⁻¹ A로 쓸 수 있고, 즉 **뉴스의 가중합**이며 가중치는 모형이 추정한다. 이로써 지표별 발표의 유의미함을 평가할 수 있다.
- **구현 예(statsmodels)**: `DynamicFactorMQ`에서 `apply()`로 새 빈티지에 갱신하고 `news()`로 두 빈티지를 비교한다. 2020Q2 미국 GDP 성장률(연율) 나우캐스트 노트북 값: 2020-02 2.68%, 03 2.52%, 04 −8.23%, 05 −37.17%, 06 −22.33%. 4월 빈티지의 개별 영향은 신규 실업수당 청구, VXO 변동성 지수, 회사채 스프레드, 산업생산이 컸고, 그룹별로 합계 약 −10.70 중 산출·소득 −3.85, 노동시장 −3.38. 5월 합계는 약 −29.30(노트북 값, 단위는 성장률 %p).
- **전제**: 발표 시차가 다른 데이터(들쭉날쭉한 끝, ragged edge)를 다루는 [혼합 빈도 요인 모형](#mariano-murasawa-approximation)과 결측 처리 EM 추정이 필요하다.
- **한계**: 가중치는 모형 가정에 의존하므로 같은 발표도 모형이 다르면 기여가 달라진다. 개정된 데이터가 들어오는 경우의 처리는 [수정 편향](#revision-bias)·[데이터 빈티지](#data-vintage)와 함께 봐야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  R["새 발표 y"] --> E["모형 예상 E[y|이전 정보]"]
  R --> N["뉴스 = y − 예상"]
  E --> N
  N --> W["가중합<br/>가중치는 모형이 추정"]
  W --> U["나우캐스트 수정"]
```

```mermaid
flowchart TB
  U["4월 나우캐스트 변화 −10.70"] --> A["산출·소득 −3.85"]
  U --> B["노동시장 −3.38"]
  U --> C["그 외 지표"]
```

## 예시
```python
res_new = res_old.apply(endog_m_new, endog_quarterly=gdp_q_new)
news = res_new.news(res_old, impact_date="2020Q2", impacted_variable="GDPC1")
print(news.summary())
```
(statsmodels `news()` 사용 흐름이며 이 글에서 실행하지 않았다. 인자 이름은 사용 버전의 문서를 확인한다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 발표값 | 새로 나온 숫자 |
| 뉴스 | 발표값 − 모형 예상 |
| 개정(revision) | 이미 나온 숫자가 고쳐지는 것 |
| [마리아노-무라사와 근사](#mariano-murasawa-approximation) | 분기·월 변수를 섞는 장치 |

## 더 읽을거리
- [Now-casting and the real-time data flow (ECB WP 1564)](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1564.pdf) — PDF 직접 읽음.
- [Large dynamic factor models, forecasting, and nowcasting (Chad Fulton)](http://www.chadfulton.com/topics/statespace_large_dynamic_factor_models.html) — 직접 읽음.
