# 카탈로그 커버리지

> 전체 항목(카탈로그) 중 **모든 사용자의 추천 목록을 합쳤을 때 한 번이라도 등장한 항목의 비율**. 추천이 카탈로그를 얼마나 폭넓게 쓰는지 보는 가장 단순한 지표다.

## 쉽게 말하면
서점에 책이 1만 권 있는데 손님들에게 추천해 준 책을 모두 모아 보니 1,200권뿐이라면 커버리지는 12%다. 나머지 8,800권은 "추천이 한 번도 안 한" 책이라 팔릴 기회조차 없었다. 다만 1,200권 중 상위 몇 권에 추천이 쏠려 있어도 숫자는 안 변한다는 점이 이 지표의 약점이다.

## 자세히
- **정의**: 사용자 u의 추천 목록을 L_u라 할 때 catalog coverage = |∪ᵤ L_u| / |I|. 추천 목록 전체의 서로 다른 항목 수를 집계하는 **집계 다양성(aggregate diversity)**과 같은 개념으로 쓰인다. 초기 정의는 Ge·Delgado-Battenfeld·Jannach의 "Beyond Accuracy: Evaluating Recommender Systems by Coverage and Serendipity"(RecSys 2010)에서 정확도 밖의 지표로 논의되었다(초록 확인, 공식 본문은 열람 못 함).
- **용도**: 낮은 커버리지는 비인기 항목이 한 번도 추천되지 않는다는 신호다(MDPI Information 2025 글 확인). 공급자 공정성·재고 소진·신제품 노출 점검에 쓴다.
- **한계**: 커버리지는 분포를 안 본다. 커버리지가 1에 가까워도 추천이 소수 항목에 몰릴 수 있어 지니 지수·엔트로피를 함께 본다([인기 편향과 커버리지](#popularity-bias-coverage)).
- **직접 계산한 장난감 실험**(항목 1,000개·사용자 2,000명·상위 10개, 인기 ∝ 1/순위^1.1):

| 추천 방식 | 커버리지 | 지니 지수 |
|---|---|---|
| 모두에게 같은 인기 상위 10 | 0.010 | 0.990 |
| 인기 비례로 뽑기 | 0.973 | 0.772 |
| 인기^0.5 비례로 뽑기 | 1.000 | 0.382 |
| 균등 무작위 | 1.000 | 0.128 |

  인기 비례 샘플은 커버리지가 0.973로 거의 최고지만 지니 지수는 0.772로 여전히 쏠려 있다. 가상 데이터이므로 수치 자체보다 "커버리지만 보면 속는다"는 점이 요지다.
- **함께 쓰는 지표**: 목록 내 다양성, 참신성, 세렌디피티(유용하면서 예상 밖). 세렌디피티는 한 글에서 "예상 밖 정도 × 관련도(상호작용했으면 1)"로 정의되며, 오프라인 점수는 롱테일·콜드스타트를 일부러 추천하면 낮게 나올 수 있어 A/B로 확인하라고 한다.

## 그림으로 보기
```mermaid
flowchart LR
    L1["사용자1 목록"] --> U["합집합"]
    L2["사용자2 목록"] --> U
    L3["사용자n 목록"] --> U
    U --> C["서로 다른 항목 수 ÷ 전체 항목 수"]
```
```mermaid
flowchart TD
    Cov["커버리지 높음"] --> Q{"지니 지수도 낮은가?"}
    Q -->|"예"| G["고르게 노출"]
    Q -->|"아니오"| B["소수에 쏠림"]
```

## 예시
```python
recommended = set().union(*[set(top_n[u]) for u in users])
catalog_coverage = len(recommended) / len(catalog)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 카탈로그 커버리지 | 추천된 항목의 비율(분포 무시) |
| 지니 지수 | 추천 노출 분포의 불평등 |
| 목록 내 다양성 | 한 목록 안 항목들의 서로 다름 |
| [참신성](#novelty-metric) | 인기가 낮은 항목일수록 큰 값 |

## 더 읽을거리
- [Beyond Accuracy: Evaluating Recommender Systems by Coverage and Serendipity (RecSys 2010)](https://dl.acm.org/doi/10.1145/1864708.1864761) — 커버리지·세렌디피티 논의(초록 수준 확인).
- [Popularity Bias in Recommender Systems: The Search for Fairness in the Long Tail (MDPI)](https://www.mdpi.com/2078-2489/16/2/151) — 커버리지의 의미와 한계.
- [Serendipity: Accuracy's Unpopular Best Friend in Recommenders (Eugene Yan)](https://eugeneyan.com/writing/serendipity-and-accuracy-in-recommender-systems/) — 세렌디피티 정의와 한계.
