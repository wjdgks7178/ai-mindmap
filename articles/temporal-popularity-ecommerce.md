# 이커머스의 시간 인식 인기도

> 주문 로그의 **시간 정보**를 이용해 MostPop(장기 합계), RecentPop(최근 몇 달), DecayPop(지수 감쇠), TrendPop(주간 순위 상승)으로 인기도를 계산하는 비개인화 기준선들. 다음 달 주문을 예측해 비교한다.

## 쉽게 말하면
"작년 내내 많이 팔린 상품"만 보지 않고 "최근 석 달 잘 팔린 상품", "최근일수록 더 무겁게 센 상품", "이번 주에 순위가 오른 상품"을 따로 계산해 어느 쪽이 다음 달 주문을 더 잘 맞히는지 본다.

## 자세히
(SciTePress ICEEECS 2025 논문 "Temporal Popularity-Based Recommender Systems for e-Commerce" 기준)
- **설정**: 달 t마다 **직전 12개월**(t−12 ~ t−1)로 점수를 만들고 **다음 1개월** 주문을 예측. 월별 폴드 평균을 보고.
- **MostPop**: 최근 12개월 주문 합. 견고하지만 빠른 수요 변화에 둔감.
- **RecentPop**: **최근 3개월**만 합산 → 신규·계절 상품에 유리.
- **DecayPop**: 최근 3개월 주문에 e^(−λΔ)를 곱해 합(Δ=일 단위 경과, λ=ln2/반감기 h).
- **TrendPop**: 연속 두 주의 주문량 순위 변화 (지난주 순위 − 이번 주 순위)/이번 주 순위. 일 판매 5건 미만 제외, 양의 점수만 남겨 상위 N.
- **결과(Table 1)**: HitRate@10 — MostPop 0.0657, RecentPop 0.0715, DecayPop 0.0713, TrendPop 0.0036. @1000에서는 0.2953 / 0.3172 / 0.3123 / 0.0795. RecentPop이 MostPop보다 모든 지표에서 낫고, DecayPop은 특히 큰 K에서 우수, **TrendPop은 크게 뒤졌다**(저자들의 해석: 안정적인 추천에는 부적합).
- 기원: RecentPop·DecayPop은 Ji 등의 인기도 기준선 재검토(arXiv 2005.13829)에서 제안됐다고 논문이 인용.
- 이 글은 한 이커머스 데이터·한 논문 결과이며 일반화에는 주의(해석).

## 그림으로 보기
```mermaid
flowchart LR
    L["주문 로그"] --> A["MostPop: 12개월 합"]
    L --> B["RecentPop: 3개월 합"]
    L --> C["DecayPop: 3개월 + 지수 감쇠"]
    L --> D["TrendPop: 주간 순위 상승"]
    A --> E["다음 달 주문 예측 (HitRate@K)"]
    B --> E
    C --> E
    D --> E
```
```mermaid
flowchart TD
    H["반감기 h일"] --> L2["λ = ln2 / h"] --> W["가중 e^(−λΔ)"]
```

## 예시
```python
def decay_pop(orders, end, h=30, win=90):
    lam = np.log(2)/h
    o = orders[(orders.date >= end - pd.Timedelta(days=win)) & (orders.date < end)]
    w = np.exp(-lam * (end - o.date).dt.days)
    return o.assign(w=w).groupby("item").w.sum()
```

## 헷갈리는 것과 비교
| 방식 | 핵심 |
|---|---|
| MostPop | 전체 기간 합 |
| RecentPop | 최근 창만 |
| DecayPop | 최근일수록 가중 |
| TrendPop | 순위 상승 폭 |

## 더 읽을거리
- [Temporal Popularity-Based Recommender Systems for e-Commerce (SciTePress, 2025)](https://www.scitepress.org/Papers/2025/142869/142869.pdf) — 정의와 Table 1.
- [A Re-visit of the Popularity Baseline in Recommender Systems (arXiv 2005.13829)](https://arxiv.org/abs/2005.13829) — 시간 정보 반영 기준선.
