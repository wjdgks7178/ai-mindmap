# 온라인 볼록 최적화와 후회

> 매 라운드 결정을 먼저 내리고 그 뒤에 손실 함수를 받는 상황에서, "나중에 보니 가장 좋았던 고정 선택"과의 누적 손실 차이인 **후회(regret)**를 줄이는 이론 틀(OCO).

## 쉽게 말하면
매일 아침 투자 비중을 정하고, 저녁에야 그날 수익률이 공개되는 게임이다. 1년 뒤 "처음부터 끝까지 한 가지 비중만 썼다면 가장 좋았을 값"과 내 누적 성과를 비교한다. 그 차이가 후회다. 시장이 어떻게 움직이든(최악의 경우에도) 후회가 시간에 비해 느리게 자라면, 평균적으로는 그 최선의 고정 전략을 따라잡는다.

## 자세히
- **프로토콜**: t = 1…T 동안 (1) 학습자가 볼록 집합 K에서 x_t를 고른다 → (2) 상대가 볼록 손실 f_t를 공개한다 → (3) 학습자는 f_t(x_t)를 잃는다. 데이터가 i.i.d.라는 가정이 없다(적대적이어도 된다).
- **후회**: Regret_T = Σ f_t(x_t) − min_{u∈K} Σ f_t(u). 목표는 후회가 **T에 대해 준선형(sublinear)**인 것. 그러면 평균 후회 Regret_T / T → 0.
- **대표 알고리즘과 경계**(Hazan 교재, Orabona 2019, 위키피디아 기준)
  - 온라인 경사 하강(OGD, Zinkevich 2003): 매번 x_{t+1} = Π_K(x_t − η∇f_t(x_t)). 일반 볼록 손실에서 후회 O(√T).
  - 강볼록 손실이면 O(log T), exp-concave 손실(온라인 뉴턴 방법 등)도 O(log T).
  - FTRL(Follow-the-Regularized-Leader)과 온라인 미러 하강(OMD)은 이를 통일하는 틀이다. Orabona는 이 둘로 책 전체를 구성한다.
- **연결**: SGD의 수렴 증명, 전문가 조언 결합(Hedge), 다중 슬롯머신(bandit), 온라인 광고 입찰이 모두 OCO의 특수 경우다. Adagrad·Adam 계열의 "적응적 학습률"도 후회 분석에서 출발했다.
- 한계: 볼록성 가정이 핵심이라 신경망(비볼록)에는 직접 적용되지 않고, 보통 "비볼록은 국소적으로 볼록하게 근사"하는 식의 직관으로만 쓴다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant L as 학습자
    participant E as 환경(상대)
    loop t = 1 … T
        L->>E: 결정 x_t 제출
        E-->>L: 볼록 손실 f_t 공개
        L->>L: f_t(x_t) 손실 확인, x_t+1 갱신
    end
    Note over L,E: 후회 = 누적 손실 − 최선의 고정 선택의 누적 손실
```
```mermaid
flowchart LR
    A["후회 O(T)<br/>선형: 학습 못 함"] --> B["후회 O(√T)<br/>일반 볼록: OGD"]
    B --> C["후회 O(log T)<br/>강볼록·exp-concave"]
```

## 예시
- 광고 추천: 매 노출마다 입찰가를 정하고 클릭 결과(손실)를 나중에 받는다. OGD로 입찰 규칙을 갱신하면 "과거를 돌아보니 최고였던 고정 입찰가"에 근접한다.
- 코드 감각: `x = project(x - eta * grad(f_t, x))`를 매 라운드 한 줄로 반복하는 것이 OGD의 전부다. 보통 η ∝ 1/√t로 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 학습 이론(PAC) | 데이터가 분포에서 뽑힌다고 가정. OCO는 적대적 순서도 허용 |
| [온라인 학습](#online-learning) | 서비스 중 계속 학습하는 큰 개념. OCO는 그 이론적 분석 틀 |
| [아웃오브코어 학습](#out-of-core-learning) | 메모리 한계가 동기. OCO는 최악 보장이 동기 |

## 더 읽을거리
- [Orabona, Online Learning: A Modern Introduction Using Convex Optimization](https://arxiv.org/abs/1912.13213) — OMD·FTRL로 정리한 최신 교재(열어 초록 확인)
- [Online machine learning — Wikipedia](https://en.wikipedia.org/wiki/Online_machine_learning) — OCO·후회·OGD 경계 요약
