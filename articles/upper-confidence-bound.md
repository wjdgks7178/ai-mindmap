# UCB (신뢰 상한)

> 선택지마다 "평균 보상 + 불확실성 보너스"를 계산해 가장 큰 쪽을 고르는 밴딧 알고리즘. 낙관적으로 가능성이 큰 쪽을 먼저 시험한다.

## 쉽게 말하면
식당 후기가 3개뿐인 집은 별점이 불확실합니다. UCB는 "이 집, 운이 나빠서 점수가 낮게 나왔을 수도 있으니 최대한 잘 쳐 주면 얼마일까?"를 계산해, 그 낙관적 점수가 가장 높은 집을 먼저 가 봅니다. 많이 가 본 집은 보너스가 줄고, 안 가 본 집은 보너스가 큽니다.

## 자세히
- **핵심 아이디어**: "불확실할 땐 낙관적으로"(optimism in the face of uncertainty). 위키백과는 Burnetas·Katehakis의 지수 기반 정책을 "optimistic approach"라고 설명합니다.
- **UCB1 점수**(Auer·Cesa-Bianchi·Fischer 2002의 알고리즘으로 널리 알려진 식, 이번에 원논문은 열지 못했다): 평균 보상 + √(2 ln t / n_i). t는 전체 시도 횟수, n_i는 선택지 i를 시도한 횟수. [UCT](#uct-algorithm)의 탐색 항이 바로 이 UCB1을 트리에 적용한 것.
- **특징**: 무작위 추첨 없이 **결정적**으로 고르고, 시도 횟수가 늘수록 보너스가 줄어 점차 최선에 집중합니다. 이론적으로 후회(regret)가 시간에 대해 로그로 느는 보장이 있는 것으로 알려져 있다.
- **변형**: UCBogram(구간별 보상 추정 후 UCB), 환경이 변하는 경우를 위한 Discounted UCB·Sliding-Window UCB. 단, 기본 UCB는 환경 변화에 빠르게 반응하지 못한다는 한계가 지적됩니다.
- **응용**(위키백과): 임상시험, 적응형 라우팅, 금융 포트폴리오, 설문 방법론, A/B 테스트·추천(최적 팔 식별).
- **Thompson 샘플링과의 관계**: 둘 다 최선일 가능성이 있는 선택지에 탐색을 할당하며, UCB의 후회 한계를 Thompson 샘플링의 베이즈 후회 한계로 옮길 수 있습니다([Thompson 샘플링](#thompson-sampling)).

## 그림으로 보기
```mermaid
flowchart LR
    A["선택지별 평균 보상"] --> S["점수 = 평균 + 보너스"]
    N["시도 횟수 적을수록"] --> B["보너스 커짐"] --> S
    S --> P["점수 최대인 선택"] --> R["보상 관측"] --> A
```

```mermaid
flowchart TD
    X["후보 A: 많이 해 봄, 평균 0.6, 보너스 작음"] --> C["합 0.65"]
    Y["후보 B: 거의 안 해 봄, 평균 0.5, 보너스 큼"] --> D["합 0.80 → B 선택"]
```

## 예시
- 광고 3종을 노출하며 클릭률을 배우는데, 노출이 적은 광고에도 기회를 주어 놓치는 것을 막는다.
- 임상시험: 효과가 불확실한 치료를 일정 비율 시험하면서 좋은 쪽에 환자를 더 배정.
- 교육: [탐색과 활용](#exploration-exploitation)의 균형을 수식 한 줄로 보여 주는 소재.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| UCB | 낙관적 점수의 최댓값을 결정적으로 선택 |
| [Thompson 샘플링](#thompson-sampling) | 믿음(사후분포)에서 값을 뽑아 확률적으로 선택 |
| [ε-greedy](#epsilon-greedy) | ε 확률로 무작위 탐색. 불확실성은 고려 안 함 |
| [UCT](#uct-algorithm) | UCB1을 게임 트리 탐색에 적용 |

## 더 읽을거리
- [Multi-armed bandit (Wikipedia)](https://en.wikipedia.org/wiki/Multi-armed_bandit) — 낙관주의 정책·변형·응용(UCB1 식은 이 페이지에 없음).
- [Thompson sampling (Wikipedia)](https://en.wikipedia.org/wiki/Thompson_sampling) — UCB와 Thompson 샘플링의 관계.
