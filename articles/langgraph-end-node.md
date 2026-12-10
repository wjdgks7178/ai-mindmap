# END와 종료 처리

> LangGraph의 **`END`는 "여기서 이 경로를 멈춘다"는 종료 표시**다. 노드가 아니라 종료 간선의 도착지이며, 모든 경로가 `END`에 닿거나 대기 중인 메시지가 없을 때 실행이 끝난다.

## 쉽게 말하면
지하철 노선도의 종점역이다. 열차(상태)가 종점에 도착하면 그 노선은 더 이어지지 않는다. 노선이 여러 갈래면 모든 열차가 종점이나 차고에 들어가야 운행이 끝난다.

## 자세히
(LangGraph Graph API·제어 흐름 문서 직접 확인, 2026-12-10.)
- 가져오기: `from langgraph.graph import END, START, StateGraph`. 고정 종료는 `graph.add_edge("node_a", END)`.
- **조건부 종료**: `add_conditional_edges`의 라우팅 함수가 노드 이름 대신 `END`를 반환하면 거기서 끝난다. 반환 타입을 `Literal["b", END]`처럼 적어 두면 읽기 쉽다.
- 실행이 끝나는 조건: 모든 노드가 비활성이고 이동 중인 메시지가 없을 때. 병렬 가지 중 하나만 `END`로 가도 나머지가 남아 있으면 계속 돈다.
- 노드마다 **정적 간선과 동적 라우팅(조건부 간선·`Command`)을 섞지 않는다.** 섞으면 두 경로가 모두 실행될 수 있다.
- 종료 조건이 보장되지 않는 루프는 [recursion_limit](#langgraph-recursion-limit)이 안전망이다. `END`는 정상 종료, 한도는 비정상 종료다.
- 컴파일은 `START`에서 시작하는 진입점이 있는지, 간선이 실제 노드를 가리키는지만 검사한다. 어느 간선도 도달하지 않는 노드는 경고 없이 컴파일되며 `Send`로만 실행될 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  S["START"] --> A["a: 모델 호출"]
  A --> R{"route(state)"}
  R -->|"도구 필요"| B["b: 도구 실행"]
  B --> A
  R -->|"완료"| E["END"]
```
```mermaid
flowchart TD
  F["fan-out"] --> P1["가지 1"]
  F --> P2["가지 2"]
  P1 --> E["END"]
  P2 --> M["가지 2 계속"]
  M --> E
```

## 예시
```python
def route(state) -> Literal["tools", END]:
    return "tools" if state["messages"][-1].tool_calls else END
builder.add_conditional_edges("agent", route)
```
마지막 메시지에 도구 호출이 없으면 `END`로 가는 것이 ReAct 에이전트의 기본 종료 방식이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| END | 정상 종료 표시(간선 도착지) |
| START | 입력이 들어오는 진입점 |
| [recursion_limit](#langgraph-recursion-limit) | step 초과 시 오류로 강제 종료 |
| [interrupt](#langgraph-interrupt) | 끝이 아니라 일시 정지 후 재개 |

## 더 읽을거리
- [LangGraph Graph API 개요](https://docs.langchain.com/oss/python/langgraph/graph-api) — END node·Edges 절, 직접 읽음.
- [LangGraph 제어 흐름](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow) — 루프와 `END` 반환 예시, 직접 읽음.
