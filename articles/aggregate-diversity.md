# 집계 다양성

> 모든 사용자의 추천 목록을 **한데 모았을 때 서로 다른 항목이 몇 개인가**. 한 사용자의 목록이 얼마나 다양한지(리스트 내 다양성)가 아니라 **시스템 전체가 카탈로그를 얼마나 넓게 쓰는지**를 본다. 카탈로그 커버리지(catalog coverage)와 거의 같은 개념이다.

## 쉽게 말하면
서점이 손님 1만 명에게 각자 맞춤 책 10권씩을 추천했는데 알고 보니 모든 손님에게 같은 베스트셀러 30권만 나갔다면, 손님마다 목록은 다양해도 서점 전체로는 30권만 쓴 것이다. 집계 다양성은 "추천으로 한 번이라도 노출된 책이 전체 재고 중 몇 권인가"를 센다.

## 자세히
- **카탈로그 커버리지 정의(Ge·Delgado-Battenfeld·Jannach, RecSys 2010, 직접 읽음)**: 문헌에서 coverage는 두 의미로 쓰인다 — ① 추천을 **생성할 수 있는 항목의 비율**(prediction coverage), ② 실제로 **한 번이라도 사용자에게 추천된 항목의 비율**(catalog coverage, Herlocker 외 2004 정의 인용). 논문은 관찰 기간 동안 반환된 추천 목록 L_j들의 합집합 크기를 카탈로그 크기로 나눠 측정하자고 제안한다. 관찰한 추천 수 N이 작을 땐 N을 늘리면 커버리지가 빠르게 늘고, N이 커지면 포화되는 지점(안정되는 N)을 관찰하라고 조언한다.
- **집계 다양성(Adomavicius & Kwon, 검색 결과 요약, 본문 미열람)**: TKDE 2012 "Improving Aggregate Recommendation Diversity Using Ranking-Based Techniques"는 top-N 목록 전체에 걸쳐 추천된 **서로 다른 항목의 수**를 대표 지표로 하고, 정확도를 비슷하게 유지하면서 이를 늘리는 순위 기법들을 제안한다. 같은 저자들의 2014년 최적화 접근은 INFORMS J. Computing에 실렸다.
- **가중 커버리지**: 쓸모없는 항목(CD를 찾는 사용자에게 DVD)을 추천에서 빼는 것은 정당하므로, 사용자에게 유용한 항목의 집합으로 가중하는 "weighted catalog coverage"도 제안된다. 롱테일 항목이나 콜드스타트 항목 추천에 더 가중을 두자는 아이디어도 있다.
- **정확도와의 트레이드오프**: 논문은 정확도가 높을수록 카탈로그 커버리지가 줄어드는 경향이 있다고 정리한다. CF에서는 평점이 많은 인기 항목이 정확하게 예측되기 쉬워 정확한 시스템이 인기 항목 위주로 추천한다. 지식 기반 시스템에서는 요구사항을 엄격히 받을수록 정확도는 올라가고 커버리지는 줄어든다.
- **세렌디피티와의 관계**: 커버리지 증가가 항상 세렌디피티로 이어지진 않지만, 세렌디피티가 늘면 커버리지도 늘어난다. 세렌디피티를 높이려면 드물게 평가된 항목까지 커버리지를 넓혀야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    U1["사용자1 top-10"] --> M["합집합"]
    U2["사용자2 top-10"] --> M
    Un["사용자 n top-10"] --> M
    M --> C["고유 항목 수 / 전체 카탈로그"]
```
```mermaid
flowchart TD
    A["추천 횟수 N 증가"] --> B["커버리지 초기에 빠르게 증가"]
    B --> C["포화 지점에서 안정"]
```

## 예시
```python
def aggregate_diversity(topn_lists, catalog_size):
    items = set()
    for L in topn_lists:
        items.update(L)
    return len(items), len(items) / catalog_size
```
사용자 10만 명에 카탈로그 5만 개인데 합집합이 2,000개면 커버리지는 4%다. 추천이 소수 인기 항목으로 쏠린다는 신호다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 리스트 내 다양성 | 한 사용자의 목록 안 항목이 서로 다른 정도 |
| 집계 다양성(카탈로그 커버리지) | 전체 사용자에 걸쳐 노출된 고유 항목 수·비율 |
| 예측 커버리지 | 추천을 만들 수 있는 항목 비율 |
| [커버리지 vs 쏠림](#coverage-vs-concentration) | 커버리지가 높아도 쏠릴 수 있는 이유 |

## 더 읽을거리
- [Beyond Accuracy: Evaluating Recommender Systems by Coverage and Serendipity (RecSys 2010)](https://web-ainf.aau.at/pub/jannach/files/Conference_RecSys2010.pdf) — 직접 읽은 원문.
- [Improving Aggregate Recommendation Diversity Using Ranking-Based Techniques (Adomavicius & Kwon)](https://experts.umn.edu/en/publications/improving-aggregate-recommendation-diversity-using-ranking-based-/) — 검색 결과로만 확인.
