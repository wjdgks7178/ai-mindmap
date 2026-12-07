# Kocsis·Szepesvári 2006

> "Bandit Based Monte-Carlo Planning" — 밴딧 알고리즘 UCB1을 몬테카를로 계획에 적용해 UCT를 처음 제안한 ECML 2006 논문(LNCS 4212, 282–293쪽).

## 쉽게 말하면
미로 지도가 너무 커서 모든 길을 못 가 본다면, 무작위로 여러 번 걸어 보고 잘 풀린 길을 더 자주 걷게 된다. 이 논문은 "어느 길을 더 걸어 볼지"를 정하는 합리적 규칙으로 도박 연구(밴딧)의 UCB1을 가져다 쓰자고 했다.

## 자세히
- **저자·출처**: Levente Kocsis, Csaba Szepesvári. ECML 2006, Springer, DOI 10.1007/11871842_29.
- **문제**: 상태 공간이 큰 마르코프 결정 문제(MDP)에서 몬테카를로 계획은 거의 유일한 실용적 접근 중 하나다.
- **기여**: 롤아웃(끝까지 시뮬레이션) 기반 계획의 각 단계 선택을 밴딧 문제로 보고 [UCB1](#ucb1)을 적용한 **UCT**(UCB applied to Trees)를 제안했다. 이후 [몬테카를로 트리 탐색](#monte-carlo-tree-search)의 사실상 표준 선택 규칙이 됐다(MCTS 서베이 arXiv 2103.04931가 "de-facto enabler"라 서술).
- **이론**: 유한 지평·할인 MDP에서 알고리즘이 일관적(consistent)이며 샘플링에 의한 추정 오차의 유한 표본 한계를 유도했다고 초록에 쓰였다. 세부 정리 내용은 본문(NYU 사본 403 차단)을 열지 못해 확인하지 못했다.
- **실험**: 여러 영역에서 비교 대상보다 "상당히 더 효율적"이라고 보고(초록 요약). 영역 이름은 미확인.
- 연관: UCB1 보너스의 계수를 정하는 [탐험 상수 c](#exploration-constant-c).

## 그림으로 보기
```mermaid
flowchart LR
    A["Auer 등 2002<br/>UCB1"] --> B["Kocsis 2006<br/>UCT"] --> C["MCTS 표준 규칙"]
```

```mermaid
flowchart TB
    R["루트에서 시작"] --> S["UCB 점수로 자식 선택"]
    S --> L["끝까지 롤아웃"]
    L --> U["경로 평균 갱신"]
    U --> R
```

## 예시
- 바둑·보드게임 AI가 수 선택에 쓰는 MCTS의 선택 단계가 이 논문의 규칙이다.
- 로봇 경로 계획·스케줄링처럼 모델로 시뮬레이션 가능한 순차 결정 문제에 적용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| UCB1 (2002) | 평평한 밴딧 문제 |
| UCT (2006) | UCB1을 트리의 각 노드에 반복 적용 |
| [몬테카를로 트리 탐색](#monte-carlo-tree-search) | 전체 틀. UCT는 그 선택 규칙 |

## 더 읽을거리
- [Bandit Based Monte-Carlo Planning (mlanthology)](https://mlanthology.org/ecmlpkdd/2006/kocsis2006ecml-bandit) — 서지·초록
- [MCTS 서베이 (arXiv 2103.04931)](https://arxiv.org/pdf/2103.04931) — UCT의 위치와 변형
