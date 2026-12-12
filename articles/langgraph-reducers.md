# 리듀서와 상태 병합

> LangGraph에서 **리듀서(reducer)** 는 노드가 돌려준 업데이트를 기존 상태 값과 **어떻게 합칠지** 정하는 함수다. 상태 키마다 하나씩 붙이며, 안 붙이면 새 값이 옛 값을 **덮어쓴다**.

## 쉽게 말하면
공유 메모장에 여러 사람이 글을 적는다고 하자. 규칙이 "덮어쓰기"면 마지막에 쓴 사람의 글만 남는다. 규칙이 "맨 아래에 이어 붙이기"면 모두의 글이 남는다. 리듀서는 이 **메모장 쓰기 규칙**이다. 키(칸)마다 규칙을 따로 정할 수 있어서, 점수 칸은 덮어쓰고 대화 기록 칸은 이어 붙인다.

## 자세히
LangGraph 공식 문서(Graph API) 기준:
- 리듀서는 `(현재 값, 업데이트)`를 받아 새 값을 돌려주는 2인수 함수다. 노드는 **일부 키만** 돌려줘도 되고, 언급 안 된 키는 유지된다.
- **기본 = 덮어쓰기**: `{"foo":1,"bar":["hi"]}`에서 `{"foo":2}`를 받으면 `foo`만 바뀐다.
- **`Annotated[list[str], operator.add]`**: 리스트 키에 붙이면 덮어쓰지 않고 이어 붙인다. `["hi"]` + `["bye"]` = `["hi","bye"]`.
- **`add_messages`**: 대화 기록용. 새 메시지는 추가하고, **같은 ID의 메시지는 제자리 갱신**한다. `operator.add`는 추가만 가능해 사람이 중간 메시지를 고치는 human-in-the-loop 편집에 못 쓴다(문서). `MessagesState`가 이를 미리 적용한 상태 클래스다([메시지 상태](#messages-state)).
- **병렬 합치기**: 같은 [슈퍼스텝](#langgraph-super-step)에서 여러 노드가 같은 키를 쓰면 그 키의 리듀서로 합쳐진다. 리듀서 없이 같은 키를 동시에 쓰면 보통 `InvalidUpdateError`가 난다(일반 지식 — 이 글에서 문서로 확인하지 못함).
- **비우기**: 합치는 리듀서에서는 빈 값을 돌려줘도 기존 값이 남는다. 값을 통째로 바꾸려면 `Overwrite`로 리듀서를 우회한다(문서가 언급, 문법은 확인 못 함).
- 직접 짜도 된다: `def keep_max(left, right): return max(left, right)`.

## 그림으로 보기
```mermaid
flowchart LR
  S["현재 상태<br/>bar = hi"] --> R{"리듀서"}
  U["노드 업데이트<br/>bar = bye"] --> R
  R -- "없음(기본)" --> O1["bar = bye"]
  R -- "operator.add" --> O2["bar = hi, bye"]
  R -- "add_messages" --> O3["ID 같으면 교체<br/>다르면 추가"]
```
```mermaid
flowchart TD
  A["노드 A"] --> M["상태 results<br/>리듀서 operator.add"]
  B["노드 B 병렬"] --> M
  C["노드 C 병렬"] --> M
  M --> N["다음 노드: 합쳐진 목록"]
```

## 예시
```python
import operator
from typing import Annotated
from typing_extensions import TypedDict

class State(TypedDict):
    topic: str                                   # 덮어쓰기
    findings: Annotated[list[str], operator.add] # 이어 붙이기
```
리서치 에이전트 3개를 병렬로 돌릴 때, 각자 `{"findings": ["..."]}`를 돌려주면 한 목록으로 모인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 리듀서 | 한 상태 키의 합치기 규칙 |
| [LangGraph 상태](#langgraph-state) | 리듀서가 붙는 키들의 묶음 |
| [add_messages](#add-messages-reducer) | 메시지용 리듀서(ID로 갱신) |
| [체크포인터](#checkpointer) | 합친 결과를 단계마다 저장 |

## 더 읽을거리
- [LangGraph Graph API — Reducers](https://docs.langchain.com/oss/python/langgraph/graph-api) — 기본 덮어쓰기, operator.add, add_messages(열어 확인)
