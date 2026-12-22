# 인기도 창 길이 정하기

> RecentPop·DecayPop에서 **몇 개월(또는 며칠)** 의 최근 데이터를 쓸지, 감쇠 반감기를 몇 일로 할지를 오프라인 지표로 고르는 일.

## 쉽게 말하면
"요즘 인기"의 '요즘'이 일주일인지, 석 달인지 정해야 한다. 너무 짧으면 잡음, 너무 길면 옛날 인기를 따라간다.

## 자세히
(SciTePress 2025 및 arXiv 2010.11060 기준)
- **논문 설정**: 월별 폴드마다 학습 창 12개월(MostPop), **3개월**(RecentPop·DecayPop), TrendPop은 연속 2주. DecayPop은 반감기 h(일)를 정하고 λ=ln2/h.
- **다른 설정 예**: Ji 등(arXiv 2010.11060)은 DecayPop을 **6개월 창, 월별 지수 감쇠**로 MovieLens-25M에서 기준선으로 썼다.
- **선택 절차(해석)**: ① 창 후보(1주·1개월·3개월·6개월), h 후보(7·14·30일) ② **시간 분할 검증 세트**에서 HitRate@K·Recall@K로 비교 ③ 선택한 설정으로 테스트 1회.
- **고려**: 계절성 상품은 같은 시기 전년 데이터도 보기, 카테고리별로 다른 창, 데이터가 희소하면 긴 창.
- **누수 주의**: 창은 반드시 예측 시점 **이전**([전역 시간 분할](#global-temporal-split)).

## 그림으로 보기
```mermaid
flowchart LR
    C["창 후보: 1주·1개월·3개월·6개월"] --> V["검증 기간 HitRate@K"] --> B["최적 창 선택"] --> T["테스트 1회"]
```
```mermaid
flowchart TD
    S["창 짧음"] --> N["잡음 큼, 신속 반응"]
    L["창 김"] --> O["안정적이나 둔감"]
```

## 예시
```python
for win in [14, 30, 90, 180]:
    for h in [7, 14, 30]:
        score = decay_pop(train, end=val_start, h=h, win=win)
        print(win, h, hit_rate(score, val_orders))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 창 길이 | 얼마나 과거까지 |
| 반감기 | 얼마나 빨리 잊는가 |
| [시간 분할](#global-temporal-split) | 평가 구간 나누기 |

## 더 읽을거리
- [Temporal Popularity-Based Recommender Systems for e-Commerce (SciTePress, 2025)](https://www.scitepress.org/Papers/2025/142869/142869.pdf) — 3개월 창과 반감기.
- [A Critical Study on Data Leakage (arXiv 2010.11060)](https://arxiv.org/abs/2010.11060) — DecayPop 6개월 설정.
