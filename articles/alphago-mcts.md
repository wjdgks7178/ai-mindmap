# 알파고의 MCTS 활용

> 알파고(2016 Nature 논문)가 몬테카를로 트리 탐색(MCTS)에 정책 신경망·가치 신경망·빠른 롤아웃을 끼워 넣어, 탐색이 유망한 수에 집중하고 잎을 더 정확히 평가하게 만든 방식. 논문은 이를 비동기 정책·가치 MCTS(APV-MCTS)라 부른다.

## 쉽게 말하면
바둑 고수는 모든 수를 따지지 않고 "둘 만한 몇 수"만 깊이 읽고, 수를 읽다가 어느 정도 가면 "이 판은 내가 유리하다"는 감으로 판단한다. 알파고의 정책망이 "둘 만한 수"를 추천하는 직관이고, 가치망이 "판세 감각"이다. MCTS는 이 두 직관을 실제 수읽기로 확인하는 뼈대다.

## 자세히
- **선택**: 각 시뮬레이션은 트리를 내려가며 `Q(s,a) + u(s,a)`가 최대인 수를 고른다. 보너스는 `u = c_puct · P(s,a) · √ΣN / (1+N)` 형태로, 정책망이 준 사전 확률 P가 높을수록 보너스가 커서 먼저 탐색된다(논문 방법 절: PUCT 계열 보너스).
- **확장**: 방문 수가 임계값 n_thr를 넘으면 자식 노드를 트리에 추가한다. 새 노드는 처음엔 트리 정책의 임시 사전 확률을 쓰고, 비동기로 GPU가 SL 정책망 p_σ를 계산하면 그 확률로 교체한다.
- **평가**: 잎은 두 가지로 평가해 섞는다. `V(s_L) = (1−λ)·v_θ(s_L) + λ·z_L` (가치망 v_θ, 빠른 롤아웃 결과 z_L). λ=0.5가 가장 좋았다. 가치망만, 롤아웃만 쓰는 변형과도 비교했다.
- **역전파**: 지나온 모든 간선의 방문 수와 Q를 갱신한다. 여러 스레드가 같은 수를 동시에 파지 않도록 **가상 손실(virtual loss)** 을 임시로 넣는다.
- **자원**: 최종 버전은 40 검색 스레드·48 CPU·8 GPU, 분산 버전은 1,202 CPU·176 GPU였다(논문 기준). 신경망 평가는 느려서 비동기로 돌린다.
- **의미**: 기존 MCTS가 정책으로 탐색 폭을 좁히거나 가치로 초깃값을 주던 것과 달리, 롤아웃 일부를 가치망으로 대체하는 "잘린 롤아웃" 계열이라고 논문이 설명한다. 이 구조는 [롤아웃 정책](#rollout-policy)의 한계를 신경망으로 보완한 것이다.

## 그림으로 보기
```mermaid
flowchart LR
    S["선택<br/>Q + P 보너스"] --> E["확장<br/>정책망이 P 계산"]
    E --> V["평가<br/>가치망 + 롤아웃"]
    V --> B["역전파<br/>Q·N 갱신"]
    B --> S
```

```mermaid
flowchart TB
    P["정책망<br/>어디를 볼까"] --> M["MCTS 트리"]
    V["가치망<br/>얼마나 유리한가"] --> M
    R["빠른 롤아웃<br/>끝까지 두기"] --> M
    M --> A["최종 착수<br/>방문 수 최대"]
```

## 예시
- 수읽기 폭 줄이기: 19×19 바둑의 합법 수는 수백 개지만, 정책망이 상위 몇 수에 확률을 몰아 주면 그 수들만 깊이 본다.
- 교육 소재: "직관(신경망) + 논리적 확인(탐색)" 조합을 사람의 전문성 모델로 설명할 때 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 알파고 MCTS | 정책망·가치망·롤아웃 혼합, 사람 기보로 사전 학습 |
| 순수 MCTS | 무작위 롤아웃, 신경망 없음 |
| [UCT](#uct) | 보너스가 방문 수로만 정해짐 |
| [롤아웃 정책](#rollout-policy) | 알파고에선 평가의 절반 |

## 더 읽을거리
- [Silver et al. 2016, Mastering the game of Go with deep neural networks and tree search (PDF)](https://gwern.net/doc/reinforcement-learning/model/alphago/2016-silver.pdf) — Fig. 3과 방법 절(직접 읽음)
- [EITCA: AlphaGo의 MCTS 역할](https://eitca.org/artificial-intelligence/eitc-ai-arl-advanced-reinforcement-learning/case-studies/classic-games-case-study/examination-review-classic-games-case-study/explain-the-role-of-monte-carlo-tree-search-mcts-in-alphago-and-how-it-integrates-with-policy-and-value-networks/) — 2차 해설
