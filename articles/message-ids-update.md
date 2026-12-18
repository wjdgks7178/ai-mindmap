# 메시지 ID로 갱신·삭제

> LangGraph의 `add_messages` 리듀서는 메시지를 단순히 뒤에 붙이지 않고, **같은 ID의 메시지가 이미 있으면 그 자리를 새 내용으로 바꾼다**. 그리고 `RemoveMessage(id=…)`를 반환하면 해당 ID의 메시지를 **상태에서 삭제**한다. 사람이 중간에 메시지를 고치는(HITL) 편집과 대화 길이 관리의 기반이다.

## 쉽게 말하면
**문서의 각 문단에 번호표**를 붙여 둔 것과 같다. "3번 문단을 이렇게 바꿔라"는 번호로 정확히 지목해 고치고, "5번 지워라"도 번호로 한다. 번호가 없으면 맨 아래에 계속 덧붙이는 수밖에 없다.

## 자세히
(LangGraph 문서 *Graph API*·*Define and update state*·*Add memory*, 직접 읽음)
- **추가+갱신**: `add_messages`는 새 메시지를 **추가**하고, **같은 ID**를 가진 기존 메시지는 **갱신**한다. 딕셔너리 약식(`{"role":"user","content":"Hi"}`)도 받아 메시지 객체로 바꾼다. 문서는 `operator.add`는 추가만 해서 **사람 개입 편집 때 기존 메시지를 제자리에서 못 고친다**고 설명한다.
- **삭제**: `RemoveMessage(id=m.id)`를 `{"messages": [...]}`로 반환하면 그 ID 메시지가 상태에서 사라진다. 모두 지우려면 `REMOVE_ALL_MESSAGES` 상수. 이 방식은 **`add_messages` 리듀서가 달린 키**(`MessagesState` 등)가 필요하다.
- **ID는 어디서 오나(해석)**: 메시지 객체가 만들어질 때 자동 부여되거나 직접 지정한다. 갱신하려면 새 메시지에 **기존과 같은 ID**를 넣어야 하므로 ID를 보존하는 것이 중요하다.
- **함정**: ① 삭제 뒤 남은 기록이 공급자 규칙에 어긋나지 않게(도구 호출 메시지만 지우고 결과를 남기면 오류) ② 갱신으로 과거 내용이 바뀌면 이전 체크포인트와 불일치가 생길 수 있어 감사 기록이 필요하면 별도 로그를 둔다(해석).

## 그림으로 보기
```mermaid
flowchart TD
    N["새 메시지 도착"] --> Q{"같은 ID가 이미 있나?"}
    Q -- 아니오 --> A["뒤에 추가"]
    Q -- 예 --> U["그 자리를 새 내용으로 교체"]
    R["RemoveMessage(id)"] --> D["해당 ID 삭제"]
```
```mermaid
sequenceDiagram
    participant 사람
    participant 그래프
    사람->>그래프: 3번 메시지 수정 (같은 ID)
    그래프->>그래프: add_messages 가 제자리 갱신
    그래프-->>사람: 수정된 상태로 재개
```

## 예시
```python
from langchain.messages import RemoveMessage

def prune(state):
    msgs = state["messages"]
    if len(msgs) > 2:
        return {"messages": [RemoveMessage(id=m.id) for m in msgs[:2]]}  # 가장 오래된 2개 삭제
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [add_messages 리듀서](#add-messages-reducer) | 이 동작을 제공하는 리듀서 자체 |
| `operator.add` | 단순 추가만. ID 갱신·삭제 불가 |
| [메시지 자르기·요약](#messages-trimming) | 길이 관리 전략. 삭제는 그 수단 중 하나 |

## 더 읽을거리
- [LangGraph: Graph API — add_messages](https://docs.langchain.com/oss/python/langgraph/graph-api) — 추가+ID 갱신(직접 읽음).
- [LangGraph: Add memory — Delete messages](https://docs.langchain.com/oss/python/langgraph/add-memory) — RemoveMessage 예(직접 읽음).
