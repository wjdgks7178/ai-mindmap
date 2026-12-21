# Netflix Prize와 RMSE

> Netflix Prize는 영화 평점 예측의 RMSE를 Netflix 기존 알고리즘보다 10% 개선하는 팀에 상금을 준 대회다. 행렬 분해가 우승 팀들의 핵심 기법으로 알려지며 추천 시스템 연구를 크게 바꿨다.

## 쉽게 말하면
"이 사람이 이 영화에 별 몇 개를 줄까"를 맞히는 시험에서, 틀린 정도(오차)를 요약한 점수가 RMSE다. 이 점수를 10% 낮추는 것이 목표였고 전 세계 수만 팀이 도전했다.

## 자세히
(Koren·Bell·Volinsky, *IEEE Computer* 2009년 8월호 본문을 PDF에서 직접 확인)
- **목표 지표**: 숨겨진 정답(held-out)에 대한 RMSE. Netflix 자체 알고리즘의 RMSE는 같은 데이터에서 **0.9514**이고, 대상(grand prize) 요건은 **RMSE 0.8563**이다. 직접 확인: 0.9514 × 0.9 = 0.8563 (10% 개선).
- **대회 구조**: 약 50만 명의 익명 고객이 1만 7천 편 넘는 영화에 매긴 1억 건 넘는 평점(1~5점)이 학습 데이터, 약 300만 건 시험 평점을 예측해 제출하면 Netflix가 정답 대비 RMSE를 계산했다. 10% 이상 개선한 첫 팀이 100만 달러를 받고, 아무도 못 하면 해마다 1위 팀에 5만 달러 Progress Prize를 줬다.
- **참가 규모**: 논문 시점에 182개국에서 4만 8천 팀이 데이터를 내려받았다.
- **BellKor의 진행**: 2007년 여름 선두에 올라 **2007 Progress Prize**를 Netflix보다 **8.43% 좋은** 점수로 수상. Big Chaos 팀과 합쳐 **2008 Progress Prize**는 **9.46%**. 논문 집필 당시에도 1위를 유지하며 10% 목표에 접근 중이었다.
- **무엇이 통했나**: 우승 제출물은 100개가 넘는 예측기 세트의 앙상블이고, 다수가 논문이 설명한 **행렬 분해의 변형**이다. 다른 상위 팀과의 대화·공개 포럼 게시글로 보아 이 방법이 가장 인기 있고 성공적이라고 저자들은 말한다([Funk MF](#funk-mf), [SVD++](#svd-plus-plus)).
- **정확도 향상 순서**(논문 그림 4): 단순 분해 → 편향 추가 → 암묵적 피드백 → 시간 요소 순으로 RMSE가 개선되고 요인 수를 늘려도 좋아진다. 시간 요소가 특히 중요하다고 한다.
- **교훈(해석)**: 평점 예측 RMSE를 줄이는 것과 실제 서비스의 추천 품질(순위·다양성·장기 만족)이 같지 않다는 비판이 이후 커졌다. 그래서 랭킹 지표와 온라인 실험으로 평가 중심이 이동했다([BPR](#bpr-ranking-loss), [A/B 테스트](#ab-test-vs-bandit)).

## 그림으로 보기
```mermaid
flowchart LR
    C["Netflix 알고리즘 RMSE 0.9514"] --> T["목표: 10% 개선"]
    T --> G["대상 요건 RMSE 0.8563"]
```
```mermaid
flowchart TD
    A["단순 분해"] --> B["+ 편향"]
    B --> C2["+ 암묵적 피드백"]
    C2 --> D["+ 시간 요소"]
    D --> E["RMSE 지속 개선"]
```

## 예시
평점 예측 모델을 평가할 때 RMSE를 쓰되, 실제 추천은 상위 10개 순위가 중요하다면 NDCG나 적중률 같은 랭킹 지표를 같이 본다. Netflix Prize의 RMSE 10%는 평점 예측 관점의 지표였다.

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| RMSE | 평점 오차 제곱평균의 제곱근 |
| Progress Prize | 연간 중간 상 |
| Grand Prize | 10% 개선 대상 |
| 랭킹 지표 | 순위 품질(NDCG 등) |

## 더 읽을거리
- [Koren 외: Matrix Factorization Techniques for Recommender Systems (2009)](https://datajobs.com/data-science-repo/Recommender-Systems-%5BNetflix%5D.pdf) — 대회 개요, BellKor 진행, RMSE 기준.
