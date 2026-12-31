# 알파-베타 가지치기

> 미니맥스 탐색에서 "어차피 최종 선택에 영향을 못 주는 가지"를 증명하고 건너뛰어, 같은 답을 훨씬 적은 계산으로 얻는 방법.

## 쉽게 말하면
체스 선수가 수를 고르다가, 이미 "이 수면 최소한 비긴다"는 길을 찾았다고 합시다. 다른 후보 수를 보는데 상대가 한 번에 나를 곤란하게 만드는 응수가 하나 보이면, 그 후보는 나머지 응수를 더 볼 필요 없이 버립니다. 이미 가진 것보다 나쁘다는 걸 알았으니까요. 알파-베타는 이 "더 볼 필요 없음"을 기계적으로 하는 규칙입니다. 답은 바뀌지 않고, 보는 양만 줄어듭니다.

## 자세히
- **두 숫자**: α(알파)는 내(최대화 쪽)가 이미 확보한 최소 점수, β(베타)는 상대(최소화 쪽)가 허용하는 최대 점수입니다. 처음엔 α = −∞, β = +∞.
- **컷오프**: 탐색 중 값이 β 이상이 되면(내 차례) 상대가 이 길을 아예 선택하지 않으므로 남은 자식 노드를 건너뜁니다. 반대쪽도 대칭입니다(값 ≤ α).
- **결과는 미니맥스와 같다**: 최종 선택에 영향 없는 가지만 자르므로 더 나은 수를 놓치지 않습니다.
- **수 순서가 성능을 좌우**: 최악(나쁜 순서)에는 가지치기가 거의 안 되어 O(b^d). 최선(좋은 수를 먼저 봄)이면 대략 b^(d/2)로, 같은 계산량으로 약 두 배 깊이를 봅니다. Wikipedia 예: 분기 36, 4수 깊이에서 100만 개 넘는 말단이 약 2,000개 수준으로 준다.
- **순서를 좋게 하는 장치**: [수 순서 정하기](#move-ordering), [킬러 휴리스틱](#killer-heuristic), [반복 심화](#iterative-deepening)(얕은 탐색 결과로 순서 정하기), [전치표](#transposition-table), [탐색 창 좁히기](#aspiration-window).
- **fail-soft / fail-hard**: 경계 밖 값을 그대로 돌려주면 fail-soft, α~β 안으로 자르면 fail-hard. 보통 fail-soft가 정보를 더 보존한다고 평가됩니다.
- **네가맥스**: 점수 부호를 뒤집어 max/min 두 함수를 하나로 합친 구현([네가맥스](#negamax)).
- **정지 탐색**: 말단에서 기물 교환이 진행 중이면 평가가 흔들리므로 [정지 탐색](#quiescence-search)으로 안정시킨다.
- **역사**: 1950년대 John McCarthy가 아이디어를 제시한 것으로 알려지며, Brudno(1963)가 독립 발표, Knuth·Moore(1975)가 분석, Pearl(1980년대 초)이 평균적 최적성을 증명했습니다.

## 그림으로 보기
```mermaid
flowchart TD
    R["내 차례 MAX: α=−∞ β=+∞"] --> A["수 A: 값 3 → α=3"]
    R --> B["수 B: 상대 MIN"]
    B --> B1["응수 1: 값 2"]
    B1 --> CUT["2 ≤ α=3 이므로<br/>B의 나머지 응수는 건너뜀 ✂"]
    R --> C["수 C 계속 탐색"]
```

```mermaid
flowchart LR
    M["미니맥스: 전부 탐색 b^d"] --> W["알파-베타 + 나쁜 순서: 거의 같음"]
    M --> G["알파-베타 + 좋은 순서: 약 b^(d/2)"]
```

## 예시
- **체스 엔진**: [Stockfish](#stockfish)는 알파-베타 탐색에 [NNUE](#nnue) 평가를 결합합니다. 탐색 깊이를 두 배로 늘리는 효과가 곧 실력입니다.
- **손으로 따라가기**(위 그림): 수 A가 3점을 확보한 뒤, 수 B에서 상대가 2점짜리 응수를 하나 찾으면 B는 최대 2점 → A보다 못하니 B의 나머지 응수를 계산하지 않습니다.
- **코드 뼈대(파이썬)**:
```python
def ab(node, depth, a, b, maxing):
    if depth == 0 or node.terminal: return node.eval()
    if maxing:
        v = float('-inf')
        for c in node.children():   # 좋은 수부터!
            v = max(v, ab(c, depth-1, a, b, False)); a = max(a, v)
            if v >= b: break
        return v
    v = float('inf')
    for c in node.children():
        v = min(v, ab(c, depth-1, a, b, True)); b = min(b, v)
        if v <= a: break
    return v
```
- 교육: 전수 탐색과 가지치기의 호출 횟수를 세어 비교하면 "같은 답, 다른 비용"이 체감됩니다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [미니맥스](#minimax) | 모든 가지를 다 봄. 알파-베타는 같은 답을 덜 보고 얻음 |
| [몬테카를로 트리 탐색](#monte-carlo-tree-search) | 무작위 시뮬레이션으로 유망한 가지에 집중. 알파-베타는 증명으로 가지를 자름 |
| [분기 한정](#branch-and-bound) | 같은 계열의 아이디어(경계로 가지 제거). 알파-베타는 2인 대립 게임용 |
| 휴리스틱 가지치기(수를 임의로 버림) | 답이 바뀔 수 있음. 알파-베타 본체는 답이 보존됨 |

## 더 읽을거리
- [Alpha-Beta (Chessprogramming wiki)](https://www.chessprogramming.org/Alpha-Beta) — 원리·복잡도·fail-soft/hard·네가맥스 구현.
- [Alpha–beta pruning (Wikipedia)](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) — 의사코드·수 순서 개선·역사.
