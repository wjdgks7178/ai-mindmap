# 내부 전용 채널(private state)

> LangGraph에서 **특정 노드들 사이에서만 오가고 그래프의 입력·출력 스키마에는 나타나지 않는 상태 키**. 중간 계산 결과를 호출자에게 노출하지 않고 다음 노드에 넘길 때 쓴다. 한 노드가 비공개 키를 반환하고, 다음 노드가 그 키를 자기 입력 타입에 선언하면 전달된다.

## 쉽게 말하면
식당 **주방 안의 쪽지**다. 요리사끼리는 "3번 테이블 알레르기 있음" 쪽지를 주고받지만 손님에게 나가는 접시(출력)에는 쪽지가 붙지 않는다. 다만 주방 문이 열려 있으면(스트리밍) 밖에서 쪽지가 보일 수 있다.

## 자세히
(LangGraph 문서 *Define and update state*, 직접 읽음)
- **구성**: `StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)`로 입력·출력 스키마를 따로 지정하면, `invoke`는 **출력 스키마의 필드만** 돌려준다(내부에서는 전체 상태를 사용).
- **private 키 만들기**: 한 노드가 `Node1Output`처럼 비공개 키(`private_data`)를 포함한 타입을 반환하고, 다음 노드는 그 키를 **입력 타입에 선언**한다. 이렇게 하면 입력·출력에 안 나타나면서 두 노드 사이에서 데이터가 전달된다.
  ```python
  def node_1(state: OverallState) -> Node1Output:   # Node1Output 에 private_data
      return {"private_data": "set by node_1"}
  ```
- **주의 — 스트리밍에서는 보인다**: 문서에 따르면 private 키도 `stream_mode="values"` 출력에는 나타난다. 노출을 줄이려면 `output_keys`로 스트림되는 채널을 제한한다(→ [스트리밍과 내부 상태 노출](#streaming-leaks-internal-state)).
- **용도(해석)**: 검색 원문·내부 점수·API 응답 같은 중간물을 최종 응답에 안 섞기, 호출자(다른 팀·클라이언트)와 합의한 계약만 노출하기([그래프 입출력 계약](#api-contract-graph)). **보안 경계는 아니다** — 같은 프로세스·같은 체크포인트에 저장되므로 민감 정보는 별도 처리가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    IN["입력 스키마"] --> N1["노드 1"]
    N1 -->|"private_data"| N2["노드 2"]
    N2 --> OUT["출력 스키마"]
    N1 -. 호출자에게 안 보임 .-> OUT
```
```mermaid
flowchart TD
    I["invoke 결과"] --> I1["출력 스키마 필드만"]
    S["stream_mode=values"] --> S1["private 키도 보일 수 있음"]
    S1 --> K["output_keys로 제한"]
```

## 예시
```python
class OverallState(TypedDict):
    question: str; answer: str
class Node1Output(TypedDict):
    private_data: str
def retrieve(state: OverallState) -> Node1Output:
    return {"private_data": "검색 원문 3개"}
def answer(state: Node1Output) -> OverallState:    # private_data 를 입력으로 받음
    return {"answer": f"요약: {state['private_data']}"}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 입력·출력 스키마 | 호출자와의 계약. private 키는 그 계약 밖의 내부 통로 |
| [부분 상태 갱신](#partial-state-update) | 노드가 바꾼 키만 반환. private 키도 같은 방식으로 반환 |
| 접근 제어 | private은 보안이 아니라 설계상의 숨김 |

## 더 읽을거리
- [LangGraph: Define and update state — Private state](https://docs.langchain.com/oss/python/langgraph/graph-api-state.md) — private 키 선언과 스트리밍 주의(직접 읽음).
