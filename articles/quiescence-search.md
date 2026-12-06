# 정지 탐색

> 정해진 깊이까지 본 뒤 곧바로 점수를 매기지 않고, 잡기 같은 격한 수가 정리될 때까지만 조금 더 탐색해 "조용한 국면"에서 평가하는 기법(quiescence search, qsearch).

## 쉽게 말하면
사진을 찍을 때 사람이 한창 뛰는 순간이 아니라 멈춘 순간에 찍어야 얼굴이 보인다. 체스에서 퀸으로 폰을 잡은 바로 그 순간에 점수를 매기면 "폰을 땄네!"처럼 보이지만, 한 수 뒤에 폰으로 퀸을 잡히면 크게 잃은 것이다. 교환이 끝나 잠잠해질 때까지 기다렸다 평가하자는 것이다.

## 자세히
(chessprogramming.org 기준)
- **지평선 효과**: 고정 깊이에서 멈추면 그 너머의 손실이 보이지 않는다. 예: 마지막 수가 QxP이면 폰을 이긴 듯하지만 PxQ가 이어진다. 피할 수 없는 손실을 지평선 너머로 미루는 수를 좋게 오판하기도 한다.
- **qsearch 동작**: 깊이 0에 닿으면 정적 평가를 바로 반환하는 대신 qsearch를 호출한다(해석). 잡기 수만 탐색해 트리를 작게 유지한다.
- **stand pat**: 현재 정적 평가를 기준값(하한)으로 삼는다. 이미 beta 이상이면 즉시 반환, 아니면 alpha를 올리고 잡기를 시험한다. 체크 상태에서는 stand pat 불가. 하한이라는 가정은 zugzwang에서 깨질 수 있다.
- **폭발 방지**: 수 정렬(MVV-LVA)을 먼저 하고, SEE가 0 미만인 잡기나 delta pruning으로 쳐낸다. 일부 엔진은 체크 회피와 제한적 체크 수도 본다.
- **한계**: 확장(extension)은 지평선 효과를 줄이지만 없애지 못한다(Hyatt). 질 나쁜 qsearch일수록 지평선 효과가 심하다(Marsland).

```
qsearch(alpha, beta):
    stand = evaluate()
    if stand >= beta: return stand
    alpha = max(alpha, stand)
    for cap in ordered_captures():
        make(cap); s = -qsearch(-beta, -alpha); unmake(cap)
        if s >= beta: return s
        alpha = max(alpha, s)
    return alpha
```

## 그림으로 보기
```mermaid
flowchart TD
    A["알파-베타 탐색"] --> D{"깊이 0?"}
    D -->|"아니오"| A
    D -->|"예"| Q["qsearch 시작"]
    Q --> SP["stand pat 기준값"]
    SP --> C["잡기만 탐색"]
    C --> E["조용해지면 평가"]
```

```mermaid
sequenceDiagram
    participant S as 고정 깊이 끝
    participant Q as qsearch
    S->>Q: QxP 직후 국면
    Q->>Q: PxQ 확인
    Q-->>S: 폰이 아니라 퀸을 잃음
```

## 예시
- 교환이 길게 이어지는 중앙 전술 국면에서, qsearch가 없으면 엔진이 "마지막으로 잡은 쪽"이 이긴다고 착각한다.
- 교육 포인트: "AI 판단은 언제 멈추느냐에 따라 달라진다". 에이전트 평가에서도 중간 상태가 아니라 안정된 결과를 채점해야 한다는 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정지 탐색 | 깊이 끝에서 잡기 위주로 연장 |
| 탐색 확장 | 중요한 수에서 깊이를 늘림(체크 확장 등) |
| 알파-베타 가지치기 | 불필요한 가지를 쳐냄 |
| [평가 함수](#chess-evaluation-function) | qsearch가 조용한 국면에서 호출 |

## 더 읽을거리
- [Quiescence Search (Chessprogramming wiki)](https://www.chessprogramming.org/Quiescence_Search) — stand pat, 가지치기, 의사코드.
- [Horizon Effect (Chessprogramming wiki)](https://www.chessprogramming.org/Horizon_Effect) — Marsland 예시와 완화책.
