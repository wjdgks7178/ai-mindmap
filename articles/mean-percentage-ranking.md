# 평균 백분위 순위 (MPR)

> 암묵적 피드백 추천에서 **정답 항목이 전체 순위의 몇 % 지점에 놓였는지**를 상호작용 세기로 가중 평균한 지표. 낮을수록 좋고, 무작위는 약 50%.

## 쉽게 말하면
시험 석차를 "몇 등"이 아니라 "상위 몇 %"로 말하는 것과 같다. 사용자가 실제로 본 프로그램이 내 추천 목록 전체(수천 개) 중 위에서 평균 몇 % 지점에 있었나를 본다. 많이 본(시청 비율이 큰) 프로그램일수록 점수에 더 크게 반영한다.

## 자세히
- **출처**: Hu·Koren·Volinsky(2008)의 암묵적 피드백 CF 논문에서 "expected percentile rank"로 소개되고 MPR로도 불린다(Spark JIRA 티켓의 설명, 검색 결과로 확인). 아래 정의는 같은 논문을 풀어 쓴 블로그(hongleixie) 본문을 열어 확인했다.
- **정의**: rank_ui = 사용자 u의 정렬된 전체 목록에서 항목 i의 백분위(0% = 최상단, 100% = 최하단). 점수 = Σ r^t_ui · rank_ui / Σ r^t_ui. 여기서 r^t_ui는 테스트 구간의 관측 세기(예: 시청 비율).
- **해석**: 낮을수록 좋다. 무작위 추천은 50% 근처. 해당 블로그는 TV 데이터에서 "본 프로그램이 상위 1% 안에 들어간 비율 약 27%"만 보고했고 전체 평균 수치는 싣지 않았다.
- **같은 논문의 α**: 신뢰도 c = 1 + α·r에서 α=40이 좋은 결과를 줬다고 한다(TV 실험은 c = 1 + 40·log(1 + r/10⁻⁸)).
- **장점**: 한 가지 컷오프(k)에 의존하지 않고 전체 순위를 쓴다. 표준화돼 비교가 쉽다(ROC AUC와 비슷한 성격이며 0.5가 무작위라는 점은 recometrics 문서가 AUC에 대해 설명).
- **단점(추정)**: 사용자는 상위 몇 개만 보는데 MPR은 아래쪽 순위도 동일하게 평가한다. 인기 항목을 맞히기 쉬워 인기 편향을 못 거른다. 이는 본문 직접 근거가 아닌 해석이다.

## 그림으로 보기
```mermaid
flowchart LR
    M["모델이 항목 전체 점수화"] --> S["사용자별 정렬 목록"]
    S --> P["정답 항목의 백분위 rank"]
    P --> W["세기 r 로 가중 평균"]
    W --> R["MPR: 낮을수록 좋음<br/>무작위 ≈ 50%"]
```
```mermaid
flowchart TD
    L1["상위 1%"] --- A["좋음"]
    L2["50%"] --- B["무작위 수준"]
    L3["하위 100%"] --- C["최악"]
```

## 예시
후보 1,000개 중 사용자가 본 영화가 12위로 추천됐다면 rank ≈ 1.2%. 같은 사용자가 본 다른 영화가 600위면 60%. 시청 비율 0.9인 영화는 0.1인 영화보다 9배 크게 평균에 들어간다.

## 헷갈리는 것과 비교
| 지표 | 차이 |
|---|---|
| MPR | 전체 순위의 백분위, 가중 평균, 낮을수록 좋음 |
| [Recall@k](#recall-at-k) | 상위 k 안에 있는지 여부만, 높을수록 좋음 |
| ROC AUC | 전체 순위 기반, 높을수록 좋음, 0.5 무작위 |
| NDCG | 상위 순위에 더 큰 가중 |

## 더 읽을거리
- [Recommendation Systems for Implicit Feedback Dataset – Part 1 (hongleixie)](https://hongleixie.github.io/blog/implicit-CF-part1) — 정의·α=40을 확인한 블로그.
- [Evaluating recommender systems (recometrics vignette)](https://cran.r-project.org/web/packages/recometrics/vignettes/Evaluating_recommender_systems.html) — 전체 순위 지표(AUC) 설명.
- [Spark SPARK-18948](https://jira.apache.org/jira/browse/SPARK-18948) — 지표 명칭 확인(검색 결과로만).
