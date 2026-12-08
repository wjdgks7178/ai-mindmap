# Kahn 알고리즘

> 들어오는 화살표가 하나도 없는 노드부터 차례로 꺼내 늘어놓으며 **위상 정렬**을 만드는 알고리즘. 끝까지 못 꺼내는 노드가 남으면 그래프에 순환이 있다는 뜻이다.

## 쉽게 말하면
수강 신청에서 선수과목이 없는 과목부터 듣는다고 하자. 하나를 듣고 나면 그 과목이 선수과목이던 과목들의 "남은 선수과목 수"가 줄어든다. 0이 된 과목을 다음에 듣는다. 끝까지 들을 수 없는 과목이 남으면 서로가 선수과목인 순환이 있는 것이다.

## 자세히
(Wikipedia Topological sorting 기준)
1. 출력 목록 L을 비우고, 들어오는 간선이 없는 노드 집합 S를 만든다.
2. S에서 노드를 꺼내 L에 붙이고 그 노드의 나가는 간선을 지운다. 그 결과 들어오는 간선이 0이 된 노드는 S에 넣는다.
3. S가 비면 간선이 남았는지 본다. 남았으면 **순환**이 있어 정렬이 불가능하고, 없으면 L이 유효한 순서다.
- **복잡도**: O(V+E).
- S를 큐·스택·집합 중 무엇으로 쓰느냐에 따라 서로 다른 유효 순서가 나온다. 순서가 유일한 것은 연속한 노드끼리 모두 간선으로 이어진 경우뿐이다.
- **대안**: 깊이 우선 탐색(DFS)에서 임시·영구 표시를 쓰는 방식(Tarjan 1976이 처음 인쇄 설명). 순환 검출도 함께 한다.
- **구현 팁**: 실제 간선을 지우지 않고 "진입 차수 배열"을 줄이면 빠르다(아래 예).
- **AI·자동화에서**: 워크플로 엔진(Airflow류)의 작업 순서, 빌드 도구, 계산 그래프의 [역전파 순서](#topological-order-backprop)를 정하는 데 쓴다. 입력은 [DAG](#directed-acyclic-graph)여야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    D["data"] --> C["clean"] --> T["train"] --> E["eval"]
    C --> E
```

```mermaid
flowchart TD
    S["진입 차수 0 노드 큐"] --> P["꺼내서 출력"]
    P --> R["이웃의 진입 차수 -1"]
    R --> Z{"0이 됐나?"}
    Z -->|"예"| S
    Z -->|"아니오"| S2["대기"]
    P --> F{"큐 비었나?"}
    F -->|"출력 수 < 전체"| CY["순환 있음"]
```

## 예시
```python
from collections import deque
def kahn(edges, nodes):
    indeg = {n: 0 for n in nodes}; adj = {n: [] for n in nodes}
    for a, b in edges: adj[a].append(b); indeg[b] += 1
    q = deque(n for n in nodes if indeg[n] == 0); out = []
    while q:
        u = q.popleft(); out.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return out if len(out) == len(nodes) else None  # None = 순환
```
직접 실행: data→clean→train→eval(+clean→eval)는 `['data','clean','train','eval']`, a↔b 순환은 `None`.
- 교육 포인트: 업무 단계 의존성(자료 수집→정제→학습→평가)을 그림으로 그린 뒤 순서를 뽑게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Kahn | 진입 차수 0부터 꺼냄(BFS 느낌), 순환을 끝에서 발견 |
| DFS 위상 정렬 | 재귀 후위 순서를 뒤집음, 순환은 탐색 중 발견 |
| 최단 경로 | 다른 문제(DAG에선 위상 순서로 선형 시간 가능) |

## 더 읽을거리
- [Topological sorting (Wikipedia)](https://en.wikipedia.org/wiki/Topological_sorting) — Kahn·DFS, 복잡도, 유일성, 응용.
