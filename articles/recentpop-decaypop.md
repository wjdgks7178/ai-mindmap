# RecentPop·DecayPop

> 인기도 기준선을 **"예측 시점 직전에 인기 있던 것"**으로 계산하는 두 가지 시간 인식 방법. RecentPop은 최근 한 달의 인기, DecayPop은 최근 6개월을 지수 감쇠로 가중한다.

## 쉽게 말하면
"역대 베스트셀러 순위"(MostPop)는 20년 전 책도, 아직 안 나온 책(데이터상)도 섞여 있다. "이번 달 베스트셀러"(RecentPop)는 지금 서점에서 실제로 팔리는 책이다. "지난 6개월 베스트셀러, 최근일수록 가중"(DecayPop)은 그 중간이다. 사람들은 지금 유행하는 것을 많이 고르니까 이쪽이 더 잘 맞는다.

## 자세히
(Ji, Sun, Zhang, Li, "A Re-visit of the Popularity Baseline in Recommender Systems", SIGIR 2020, arXiv 2005.13829)
- **MostPop의 약점**: 학습 데이터 전체의 상호작용 수로 순위를 매긴다. ① 사용자가 실제로 상호작용하던 시점에 무엇이 인기였는지 무시 ② 사용자의 마지막 상호작용 이후에 출시된 항목도 추천해 버린다(불가능한 추천, 적중 불가).
- **RecentPop**: 사용자의 테스트 시점 t0 직전 구간 [t0−Δt, t0]의 평점 수로 순위. 논문은 Δt=1개월.
- **DecayPop**: t0 이전 6개월의 월별 평점 수를 가중합. 가중치는 e^(−tm), tm∈[1,6]이 몇 달 전인지(1이 가장 최근). 반감기 같은 별도 파라미터는 본문에 명시되지 않음.
- **결과(MovieLens 20M, 2010-03-31~2015-03-31의 29,431개 테스트 인스턴스, HR@10 / NDCG@10)**: MostPop 0.0462/0.0248, RecentPop 0.0845/0.0440, DecayPop 0.0843/0.0441. 시간 인식만으로 70~83% 향상. 두 방법은 거의 비슷하고 DecayPop이 근소하게 앞서는 지표가 많다.
- **부가 관찰**: 영화 소비가 적은 사용자는 대중을 따라 인기작을 많이 평가하고, 헤비 사용자는 자기 취향 기준으로 평가하는 경향. → 인기도 기준선이 잘 맞는 사용자군이 따로 있다.
- 한계: 영화 평점 데이터 하나에서의 결과라, 다른 도메인에선 창(window) 길이를 다시 정해야 한다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    T0["예측 시점 t0"] --> R["RecentPop<br/>최근 1개월 인기 순위"]
    T0 --> D["DecayPop<br/>최근 6개월<br/>월별 가중 e^-tm"]
    T0 --> M["MostPop<br/>전체 누적 인기"]
```
```mermaid
flowchart TD
    A["월별 평점 수 6개월치"] --> B["최근 달일수록 큰 가중"]
    B --> C["가중합 = 항목 점수"]
    C --> E["점수 높은 순으로 추천"]
```

## 예시
```python
# DecayPop 아이디어(개념 코드)
score[item] = sum(count[item, m] * math.exp(-m) for m in range(1, 7))
```
뉴스·이커머스 홈 화면의 "요즘 인기" 영역을 만들 때, 창 길이를 1개월·6개월로 바꿔 가며 오프라인 지표로 비교해 정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MostPop | 전 기간 누적, 시간 무시 |
| RecentPop | 최근 창만, 단순 |
| DecayPop | 여러 달을 지수 가중 |
| [인기도 기준선](#popularity-baseline-recsys) | 이들의 상위 개념 |

## 더 읽을거리
- [A Re-visit of the Popularity Baseline in Recommender Systems (arXiv 2005.13829)](https://arxiv.org/abs/2005.13829) — 정의·실험 원문(HTML판 확인).
- [Manuel1598/Performance-Analysis-of-Time-Aware-Popularity-Based-Recommender-Systems](https://github.com/Manuel1598/Performance-Analysis-of-Time-Aware-Popularity-Based-Recommender-Systems) — 세션 기반 추천에서의 비교 구현(검색 결과로만 확인).
