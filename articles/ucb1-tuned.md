# UCB1-Tuned

> UCB1의 탐험 보너스에 "각 선택지의 실제 결과 흔들림(분산)"을 넣어 더 똑똑하게 탐험하는 변형. 실험에선 UCB1보다 훨씬 좋지만 이론적 후회 한계는 증명되지 않았다.

## 쉽게 말하면
식당 두 곳을 고른다고 하자. 한 곳은 늘 비슷한 맛, 다른 곳은 어떤 날은 최고고 어떤 날은 최악이다. 늘 비슷한 곳은 몇 번만 가도 믿을 수 있지만, 들쑥날쑥한 곳은 더 가 봐야 평가가 선다. UCB1-Tuned는 "들쑥날쑥한 선택지일수록 더 시험해 본다"는 감각을 식에 넣은 것이다.

## 자세히
- **출처**: Auer, Cesa-Bianchi, Fischer (2002) 「Finite-time Analysis of the Multiarmed Bandit Problem」 실험 절. 저자들은 정리 1의 한계를 "실용적으로 더 다듬을 수 있다"며 UCB1-Tuned를 소개한다.
- **식**(torchrl 문서 표기): `score_i = 평균_i + √( ln N / N_i × min(0.25, V_i) )`, `V_i = (보상² 평균_i) − 평균_i² + √( c·ln N / N_i )`. 여기서 N은 부모 방문 수, N_i는 선택지 i 시도 수, 기본 c=2.0.
- **핵심 아이디어**: UCB1은 분산을 모르고 최악을 가정해 보너스를 넉넉히 준다. Tuned는 표본 분산(보상² 평균 − 평균²)에 편향 보정 항을 더한 V_i로 대체한다.
- **1/4 상한**: 보상이 [0,1]일 때 분산의 최댓값이 0.25(베르누이 분산의 상한)이므로 min으로 자른다. 그래서 [보상 정규화](#reward-normalization)가 전제다.
- **성능**: 논문은 "거의 모든 실험에서 UCB1보다 상당히 낫지만 후회 한계는 증명하지 못했다"고 쓴다. 또한 잘 튜닝한 εₙ-탐욕과 대체로 비슷하고 UCB2보다 약간 낫다고 요약한다. εₙ-탐욕은 파라미터가 어긋나면 성능이 급락한다는 점이 Tuned의 장점.
- 방문 0회인 선택지는 매우 큰 점수를 줘 먼저 시도한다(torchrl 구현 주석).

## 그림으로 보기
```mermaid
flowchart LR
    R["관측 보상들"] --> M["평균"]
    R --> V["분산 추정 V"]
    V --> CAP["min(1/4, V)"]
    CAP --> B["탐험 보너스"]
    M --> S["선택 점수"]
    B --> S
```

```mermaid
flowchart TB
    U["UCB1<br/>보너스 고정 공식"] --> T["UCB1-Tuned<br/>분산 반영"]
    T --> E["실험 우수"]
    T --> X["후회 한계 증명 없음"]
```

## 예시
- 광고 A/B 테스트: 클릭률이 안정적인 배너는 빨리 수렴하고, 클릭이 들쭉날쭉한 배너는 더 노출해 본다.
- 코드: torchrl에 `UCB1TunedScore`가 있어 MCTS 노드의 win_count·visits·sum_squared_rewards를 넣으면 점수를 계산한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [UCB1](#ucb1) | 분산을 안 쓰고 이론 보장이 있음 |
| UCB1-Tuned | 분산 사용, 실험 우수, 증명 없음 |
| [ε-탐욕](#epsilon-greedy) | 무작위 탐험, 튜닝 민감 |
| [탐험 상수 c](#exploration-constant-c) | 보너스 배율 조절 |

## 더 읽을거리
- [Auer et al. 2002 (PDF)](https://cesa-bianchi.di.unimi.it/Pubblicazioni/ml-02.pdf) — UCB1-Tuned 원 소개와 실험
- [torchrl UCB1TunedScore 문서](https://docs.pytorch.org/rl/stable/reference/generated/torchrl.modules.mcts.UCB1TunedScore.html) — 식과 구현 파라미터
