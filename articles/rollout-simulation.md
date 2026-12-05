# 롤아웃 시뮬레이션

> 어떤 국면에서 끝까지 모의로 두어(보통 무작위나 가볍게 유도된 수로) 승패를 얻고, 그 결과를 승률 추정에 쓰는 단계. MCTS의 세 번째 단계.

## 쉽게 말하면
"여기서부터 눈 감고 끝까지 둬 보니 이겼다/졌다"를 수십 번 반복해 대략의 승률을 얻는 것이다. 한 번 한 번은 거칠지만 많이 모으면 쓸 만한 감이 된다.

## 자세히
(Wikipedia 「Monte Carlo tree search」, DeepMind 블로그 기준)
- **MCTS 안에서**: 선택 → 확장 → **시뮬레이션** → 역전파. 시뮬레이션은 새 노드에서 끝까지 두는 단계로, 보통 무작위나 가볍게 유도된 수를 쓴다. 결과(승패)는 경로를 따라 역전파되어 승수·방문 수를 갱신한다([몬테카를로 트리 탐색](#monte-carlo-tree-search)).
- **장점**: 손으로 만든 평가 함수 없이 규칙(수 생성과 종료 판정)만 있으면 된다([체스 평가 함수](#chess-evaluation-function)와 대비).
- **AlphaGo의 변화**: 이전 AlphaGo는 빠른 무작위 대국(롤아웃)으로 승률을 추정했다. AlphaGo Zero는 롤아웃을 쓰지 않고 신경망의 국면 평가에 의존한다(DeepMind 블로그, [정책·가치 머리](#policy-value-heads)).
- **한계**: 무작위 대국은 노이즈가 크고, 선택적 확장 탓에 함정 수순을 놓칠 수 있다(MCTS 문서의 단점).
- 일반적 응용: 불확실한 결과를 시뮬레이션으로 평균 내는 몬테카를로 방법의 한 사례다(일반 설명).

## 그림으로 보기
```mermaid
flowchart LR
    N["새 노드"] --> R["끝까지 모의 대국"] --> W["승/패"] --> B["경로를 따라 역전파"]
```

```mermaid
flowchart TB
    A["AlphaGo: 롤아웃 + 신경망"] --> Z["AlphaGo Zero: 신경망만"]
```

## 예시
- 틱택토: 한 수를 둔 뒤 무작위로 끝까지 20번 둬서 승률이 높은 수를 고르는 간단한 AI를 직접 만들어 보기.
- 교육: 동전 던지기를 반복해 확률을 추정하는 몬테카를로 개념과 연결.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 롤아웃 | 끝까지 모의로 두어 결과 얻기 |
| 가치망 평가 | 신경망이 한 번에 승률 추정 |
| [UCT](#uct) | 어느 노드를 시뮬레이션할지 정하는 규칙 |

## 더 읽을거리
- [Monte Carlo tree search (Wikipedia)](https://en.wikipedia.org/wiki/Monte_Carlo_tree_search) — 4단계.
- [AlphaGo Zero: Starting from scratch (DeepMind)](https://deepmind.google/discover/blog/alphago-zero-starting-from-scratch/) — 롤아웃 제거.
