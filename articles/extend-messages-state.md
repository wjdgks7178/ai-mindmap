# MessagesState 확장

> LangGraph의 **`MessagesState`**는 `messages` 키에 `add_messages` 리듀서가 이미 달린 기본 상태 클래스다. 이 클래스를 **상속**하고 필드를 더하면(`summary`, `extra_field` 등) 대화 기록 처리는 그대로 두고 필요한 키만 추가한 상태를 만들 수 있다.

## 쉽게 말하면
**기본형 양식 위에 칸을 몇 개 더 붙인 사내 양식**이다. 대화 기록 칸은 이미 있고 규칙도 정해져 있다. 우리는 "요약", "사용자 등급" 같은 칸만 더하면 된다.

## 자세히
(LangGraph 문서 *Define and update state*·*Add memory*, 직접 읽음)
- **기본 제공**: `MessagesState`는 `messages` 키에 `add_messages` 리듀서가 적용된 **미리 만든 클래스**다(추가 + ID 갱신, [메시지 ID 갱신](#message-ids-update)).
- **확장 방법**: 상속해서 필드를 더한다.
  ```python
  from langgraph.graph import MessagesState

  class State(MessagesState):
      extra_field: int      # 커스텀 키 (리듀서 없음 → 덮어쓰기)
  ```
  *Add memory* 문서의 요약 예도 같은 방식으로 `summary: str`을 더한다.
- **리듀서 규칙은 그대로**: 더한 키에 리듀서를 달지 않으면 덮어쓰기. 누적이 필요하면 `Annotated[…, 함수]`를 붙인다([사용자 정의 리듀서](#custom-reducer-function)).
- **노드 반환**: 노드는 바꾼 키만 반환한다([부분 갱신](#partial-state-update)). 예: `{"summary": text, "messages": [RemoveMessage(...)]}`.
- **언제 쓰나(해석)**: 챗봇처럼 대화가 중심인 그래프. 대화가 아닌 구조화된 작업 상태가 중심이면 처음부터 `TypedDict`로 정의하고 필요할 때만 `messages`를 넣는 편이 명확하다.

## 그림으로 보기
```mermaid
flowchart TD
    B["MessagesState<br/>messages + add_messages"] --> E["내 State(MessagesState)"]
    E --> F1["extra_field: int"]
    E --> F2["summary: str"]
```
```mermaid
flowchart LR
    N["노드"] -->|"{summary: ..., messages: [...]}"| S["State"]
    S --> R1["summary 덮어쓰기"]
    S --> R2["messages 는 add_messages로 병합"]
```

## 예시
```python
from langgraph.graph import MessagesState

class State(MessagesState):
    summary: str          # 이전 대화 요약

def summarize(state: State):
    ...
    return {"summary": "지금까지: ...", "messages": [RemoveMessage(id=m.id) for m in state["messages"][:-2]]}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [add_messages 리듀서](#add-messages-reducer) | 리듀서 자체. MessagesState는 그것이 달린 기본 클래스 |
| `TypedDict` 직접 정의 | 모든 키를 직접 선언. 대화가 없는 그래프에 적합 |
| [메시지 자르기·요약](#messages-trimming) | 확장한 `summary` 키를 쓰는 대표 사례 |

## 더 읽을거리
- [LangGraph: Define and update state](https://docs.langchain.com/oss/python/langgraph/graph-api-state.md) — MessagesState 확장 예(직접 읽음).
- [LangGraph: Add memory](https://docs.langchain.com/oss/python/langgraph/add-memory) — summary 키 추가 예(직접 읽음).
