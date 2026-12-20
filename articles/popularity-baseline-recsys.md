# 인기도 기준선

> "가장 많이 소비된 항목"을 모두에게 똑같이 추천하는 비개인화 방법. 단순하지만 의외로 강해서, 복잡한 추천 모델은 먼저 이것을 이겨야 한다.

## 쉽게 말하면
식당 입구에 "오늘 가장 많이 팔린 메뉴 TOP 10" 판을 세워 두는 것이다. 손님이 누구인지 몰라도 대체로 무난하게 통한다. 개인 취향을 맞추는 점원은 적어도 이 판보다는 나아야 존재 이유가 있다.

## 자세히
(Ji et al., "A Re-visit of the Popularity Baseline in Recommender Systems", SIGIR 2020 기준)
- **MostPop**: 훈련 세트의 상호작용 총횟수로 항목을 줄 세운다. 비개인화이며 추천 평가에서 가장 널리 쓰이는 기준선이다.
- **문제 제기**: 저자들이 논문 12편과 툴킷 6개를 살핀 결과 인기를 모호하게 정의하거나 훈련 세트 전체 횟수로 계산했다. leave-one-out 분할에서는 사용자의 마지막 상호작용 이후에 개봉한 영화를 추천해 **절대 적중할 수 없는** 일이 생긴다.
- **시간 인식 변형**: **RecentPop** = 사용자의 마지막 상호작용 직전 1개월간 받은 평점 수. **DecayPop** = 직전 6개월을 월별 지수 감쇠 가중으로 합산. 둘 다 여전히 비개인화다.
- **결과**: MovieLens-20M(1995~2015), 최근 5년 시험 29,431건, HR·NDCG 평가에서 RecentPop이 MostPop 대비 약 **70~83%** 향상(HR@10 0.0462 → 0.0845). DecayPop은 4개 지표 중 3개에서 최고.
- **사용자 활동 관찰**: 평점을 적게 남긴 사용자일수록 인기 영화를 더 평가해 인기도가 잘 통하고, 많이 남긴 사용자는 자기 관심 위주다.
- **주의(검색 요약, 원문 미확인)**: Jannach 등(UMAP 2013)은 인기 기반이 정밀도·재현율에서 비교적 강한 기준선이지만 인기만 추천하면 판매 다양성·카탈로그 커버리지가 줄어든다고 지적한다.
- **콜드 스타트 폴백**: 정보가 없는 신규 사용자에게 쓰는 기본값이다([온보딩](#new-user-onboarding-preferences), [콜드 스타트](#recsys-cold-start)).

## 그림으로 보기
```mermaid
flowchart LR
    L["상호작용 로그"] --> C["항목별 횟수 집계"]
    C --> S["내림차순 정렬"]
    S --> T["모든 사용자에게 TOP-K"]
```
```mermaid
flowchart TD
    M["MostPop: 전체 기간 횟수"] --> Z["시간 무시, 미래 항목 추천 가능"]
    R["RecentPop: 최근 1개월"] --> Y["시점 반영"]
    D["DecayPop: 6개월 지수 감쇠"] --> Y
```

## 예시
쇼핑몰 신규 방문자에게 "최근 7일 베스트셀러"를 보여 주고, 개인화 모델의 Hit Rate가 이 기준선보다 낮으면 모델을 배포하지 않는다. 기준선은 "전체 기간 누적"이 아니라 "추천 시점 직전 기간"으로 계산해야 공정하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MostPop | 누적 횟수 상위, 시간 무시 |
| RecentPop·DecayPop | 최근·감쇠 가중 인기 |
| 개인화 추천 | 사용자별로 다름 |
| [기준선 먼저 원칙](#benchmark-first-principle) | 시계열 예측에서도 같은 습관 |

## 더 읽을거리
- [A Re-visit of the Popularity Baseline in Recommender Systems (arXiv 2005.13829)](https://ar5iv.labs.arxiv.org/html/2005.13829) — RecentPop·DecayPop 정의와 결과.
- [Wikipedia: Cold start (recommender systems)](https://en.wikipedia.org/wiki/Cold_start_(recommender_systems)) — 인기 항목 폴백.
