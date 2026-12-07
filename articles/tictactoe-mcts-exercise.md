# 틱택토 MCTS 실습

> 틱택토로 몬테카를로 트리 탐색(MCTS)을 처음부터 구현해 보는 작은 연습. 약 60줄 파이썬으로 무작위 상대를 압도하는 AI가 나온다.

## 쉽게 말하면
바둑 AI의 핵심 아이디어를 가장 작은 게임에서 손으로 만져 보는 것이다. 규칙이 단순해 코드가 짧고, 결과가 바로 숫자로 확인된다.

## 자세히
- **4단계 반복**: ① 선택 — UCB 점수가 높은 자식으로 내려가기, ② 확장 — 안 해 본 수 하나 추가, ③ 롤아웃 — 끝까지 무작위로 두기, ④ 역전파 — 경로의 방문 수와 승점 갱신. 선택 점수는 평균 승점 + C·√(ln N / n)이고 C=1.4(≈√2)로 썼다([UCB1](#ucb1), [탐험 상수 c](#exploration-constant-c)).
- **구현 핵심 코드**:
```python
def mcts(b, p, iters, c=1.4):
    root = N(tuple(b), p)
    for _ in range(iters):
        nd = root
        while not nd.un and nd.ch:                 # 선택
            nd = max(nd.ch, key=lambda k: k.w/k.n + c*math.sqrt(math.log(nd.n)/k.n))
        if nd.un:                                  # 확장
            m = nd.un.pop(random.randrange(len(nd.un)))
            ...
        r = rollout(nd.b, nd.p)                    # 롤아웃
        while nd:                                  # 역전파
            nd.n += 1; nd.w += ...; nd = nd.par
    return max(root.ch, key=lambda k: k.n).mv      # 방문 수 최다 수
```
- **포인트**: 각 노드의 승점은 "그 노드로 오게 한 플레이어" 관점으로 기록해야 한다. 상대 관점과 섞으면 약해진다(구현 시 주의).
- **직접 실행 결과**(이 루틴, seed 1, 탐색 200회/수, 100판씩):

| 선공 X | 후공 O | X 승 | O 승 | 무승부 |
|---|---|---|---|---|
| MCTS 200 | 무작위 | 100 | 0 | 0 |
| 무작위 | MCTS 200 | 1 | 96 | 3 |
| MCTS 200 | MCTS 200 | 19 | 0 | 81 |

- **해석**: 무작위 상대에겐 사실상 전승, MCTS끼리는 대부분 무승부다. 틱택토는 양쪽이 잘 두면 무승부라는 알려진 사실과 맞는다(일반 상식). 선공이 19번 이긴 것은 탐색 200회가 완벽하지 않아 후공이 가끔 실수한 결과로 보인다(추정).
- 확장 아이디어: 탐색 횟수(50, 200, 1,000)별 승률, C 값 비교, 롤아웃을 약한 휴리스틱으로 교체([시뮬레이션 잡음](#simulation-noise)).

## 그림으로 보기
```mermaid
flowchart LR
    S["선택"] --> E["확장"] --> R["롤아웃"] --> B["역전파"] --> S
```

```mermaid
flowchart TB
    Root["현재 판"] --> A["수 A: n=120, w=80"]
    Root --> B["수 B: n=50, w=20"]
    Root --> C["수 C: n=30, w=10"]
    A --> Best["방문 수 최다 → 선택"]
```

## 예시
- 위 코드로 `play(200, 0)`을 100번 돌려 승률 확인.
- 학습 자료로: 수강생이 "롤아웃 횟수를 10으로 줄이면 어떻게 되나?"를 직접 실험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이 실습의 MCTS | 신경망 없이 무작위 롤아웃만 사용 |
| AlphaZero | 롤아웃 대신 정책·가치망 사용 |
| 미니맥스 | 전체 트리를 완전 탐색(틱택토는 가능) |
| [몬테카를로 트리 탐색](#monte-carlo-tree-search) | 이 실습이 구현하는 알고리즘 |

## 더 읽을거리
- [MCTS 서베이 (arXiv 2103.04931)](https://arxiv.org/pdf/2103.04931) — UCT 식과 변형
- [Bandit Based Monte-Carlo Planning](https://mlanthology.org/ecmlpkdd/2006/kocsis2006ecml-bandit) — UCT 원 논문 서지
