# 부분 상태 갱신

> LangGraph에서 **노드는 상태 전체를 돌려주지 않고, 자기가 바꾼 키만 딕셔너리로 반환**한다. 나머지 키는 현재 값을 그대로 유지한다. 그리고 상태를 직접 수정(mutate)하지 말고 "업데이트"를 반환하는 것이 규칙이다.

## 쉽게 말하면
공동 작업 화이트보드에서 **내가 고친 칸에만 새 메모를 붙이는** 것과 같다. 보드 전체를 새로 그려 올리면 다른 사람이 쓴 칸까지 덮어쓸 수 있다. "이 칸만 이렇게 바꿨어요"라고만 알리면 안전하다.

## 자세히
(LangGraph 문서 *Define and update state*, 직접 읽음)
- **규칙**: 노드가 반환한 딕셔너리의 키만 상태에 반영된다. 예: 상태에 `messages`와 `extra_field`가 있을 때 `return {"extra_field": 10}`이면 `messages`는 그대로다.
- **리듀서와의 관계**: 반환한 키에 **리듀서가 없으면 덮어쓰기**, 있으면(예: `operator.add`) 리듀서가 기존 값과 합친다([리듀서](#langgraph-reducer)). 즉 "부분 갱신"은 *어느 키를 바꿀지*, 리듀서는 *바꿀 때 어떻게 합칠지*를 정한다.
- **직접 수정하지 말 것**: 문서는 노드가 상태를 변형하지 말고 **업데이트를 반환**하라고 한다. 상태 객체를 그 자리에서 고치면 체크포인트·병렬 실행에서 일관성이 깨질 수 있다(해석).
- **비우기 주의**: 병합형 리듀서에서는 빈 리스트를 반환해도 필드가 **비워지지 않는다**. 비우려면 `Overwrite([])`로 감싼다([리듀서 우회](#overwrite-bypass-reducer)).
- **이점(해석)**: 병렬 노드가 서로 다른 키만 반환하면 충돌 없이 합쳐지고, 로그에서도 "이 노드가 무엇을 바꿨나"가 한눈에 보인다.

## 그림으로 보기
```mermaid
flowchart LR
    S["현재 상태<br/>messages, extra_field"] --> N["노드 실행"]
    N --> U["반환: {extra_field: 10}"]
    U --> M["상태 병합"]
    M --> S2["messages 그대로<br/>extra_field = 10"]
```
```mermaid
flowchart TD
    A["키에 리듀서 있음"] --> A1["기존 값과 합침"]
    B["키에 리듀서 없음"] --> B1["새 값으로 덮어씀"]
    C["반환하지 않은 키"] --> C1["변화 없음"]
```

## 예시
```python
from typing import Annotated
from typing_extensions import TypedDict
from operator import add

class State(TypedDict):
    messages: Annotated[list[str], add]
    extra_field: int

def node(state: State):
    return {"extra_field": 10}      # messages 는 건드리지 않음
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [리듀서](#langgraph-reducer) | 같은 키를 여러 번 쓸 때 합치는 규칙. 부분 갱신은 어떤 키를 쓰는가 |
| [Command](#command-resume) | 상태 갱신과 다음 노드 이동을 함께 반환. 부분 갱신은 상태 쪽 규칙 |
| 상태 직접 수정 | 금지. 업데이트를 반환 |

## 더 읽을거리
- [LangGraph: Define and update state](https://docs.langchain.com/oss/python/langgraph/graph-api-state.md) — 리듀서·부분 갱신·Overwrite(직접 읽음).
