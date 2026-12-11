# 도달 불가 노드와 Send

> LangGraph에서 **들어오는 간선이 하나도 없는 노드**도 오류 없이 컴파일된다. 그런 노드는 평소엔 실행되지 않고, **`Send`로 직접 보낼 때만** 실행된다. 이것이 맵-리듀스(오케스트레이터-워커) 패턴의 기반이다.

## 쉽게 말하면
회사 조직도에 어디에도 연결되지 않은 부서가 있어도 서류상 문제는 없다. 그 부서는 누군가 "이 건은 그쪽에 직접 넘겨" 하고 서류를 보낼 때만 일한다. 서류의 개수만큼 몇 번이고 불릴 수 있다.

## 자세히
(LangChain 공식 Graph API 문서 기준)
- **컴파일**: 어떤 간선도 닿지 않는 노드는 "경고 없이 컴파일"된다. 오타로 간선을 잘못 연결해도 조용히 지나갈 수 있으니 주의.
- **`Send(node, input)`**: 첫 인자는 목표 노드 이름, 둘째는 그 호출에 줄 입력. 라우팅 함수가 `[Send("generate_joke", {"subject": s}) for s in state["subjects"]]`처럼 리스트를 반환하면, 같은 노드가 항목별로 따로 실행된다.
- **언제 쓰나**: 같은 노드를 **항목마다 한 번씩** 서로 다른 입력으로 돌려야 하고, 항목 수가 **실행 중에야** 정해질 때(맵-리듀스, 오케스트레이터-워커). 일반 간선은 그래프 구조가 빌드 시점에 고정되어 이를 못 한다.
- **결과 합치기**: 워커들이 공유 상태 키에 쓰면 **리듀서**(예: 리스트 이어 붙이기)가 합친다.
- **도달 불가 노드 vs Send**: Send의 목적지 노드는 간선이 없어도 되므로, "간선 없는 노드가 있다 = 버그"가 아닐 수 있다. 반대로 Send를 쓸 의도가 없었다면 연결 누락 버그다. 그래서 시각화(draw_mermaid)로 의도를 확인한다.
- **병렬성**: Send로 보낸 호출들은 다음 슈퍼스텝에 병렬로 실행된다.

## 그림으로 보기
```mermaid
flowchart LR
    A["node_a"] -->|"조건부 간선: Send × N"| W1["generate_joke #1"]
    A --> W2["generate_joke #2"]
    A --> W3["generate_joke #3"]
    W1 --> R["리듀서가 결과 합침"]
    W2 --> R
    W3 --> R
    note["generate_joke에는 들어오는 일반 간선이 없다"] -.-> W1
```

## 예시
```python
from langgraph.types import Send

def continue_to_jokes(state):
    return [Send("generate_joke", {"subject": s}) for s in state["subjects"]]

graph.add_conditional_edges("node_a", continue_to_jokes)
```
문서 N개를 각각 요약하는 워커를 문서 수만큼 띄우고 요약들을 하나의 리스트로 모은다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 간선 | 고정 구조, 한 번 실행 |
| 도달 불가 노드 | 컴파일은 되나 평소엔 실행되지 않음 |
| `Send` | 런타임에 N번, 입력을 다르게 호출 |
| [병렬 가지의 종료](#parallel-branch-termination) | 병렬 호출이 끝나는 시점 규칙 |

## 더 읽을거리
- [LangGraph Graph API 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — Send API, 간선 없는 노드(열어서 읽음)
