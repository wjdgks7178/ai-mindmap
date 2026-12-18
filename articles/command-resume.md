# Command(resume)

> LangGraph에서 **`interrupt()`로 멈춘 그래프를 다시 움직이게 하는 입력**. 같은 `thread_id`로 `graph.invoke(Command(resume=값), config)`를 호출하면, 그 `값`이 멈췄던 `interrupt()`의 **반환값**이 되어 노드가 이어서 실행된다. `Command`는 상태 갱신(`update`)과 이동(`goto`)도 한 번에 표현한다.

## 쉽게 말하면
**일시정지된 영상의 재생 버튼**이다. 단순히 재생만 하는 게 아니라 "이 답을 들고 계속 재생해"라는 값을 함께 건넨다. 결재자의 "승인" 도장이 결재 대기 중이던 서류에 찍혀 돌아오는 것과 같다.

## 자세히
(LangGraph 문서 *Interrupts*·*Use the graph API*, 직접 읽음)
- **재개 호출**
  ```python
  from langgraph.types import Command
  config = {"configurable": {"thread_id": "thread-1"}}
  result  = graph.invoke({"input": "data"}, config=config, version="v2")   # → interrupt에서 멈춤
  resumed = graph.invoke(Command(resume=True), config=config, version="v2") # → 재개
  ```
  **같은 `thread_id`**여야 저장된 체크포인트를 찾는다.
- **값의 의미**: `resume=`에 넣은 값이 `interrupt()`가 **반환하는 값**이다(승인 여부 `True/False`, 사람이 고친 텍스트, 도구 인자 덮어쓰기 값 등). JSON 직렬화 가능한 값을 쓴다.
- **여러 interrupt 동시 재개**: 병렬 가지가 함께 멈췄다면 **interrupt ID → 값** 딕셔너리로 한 번에 재개한다.
  ```python
  resume_map = {i.id: f"answer for {i.value}" for i in interrupted.interrupts}
  result = graph.invoke(Command(resume=resume_map), config, version="v2")
  ```
- **노드는 처음부터 다시 실행**: 재개되면 멈춘 노드가 **처음부터** 실행되고 `interrupt()` 호출 지점에서 재개 값이 반환된다. 앞부분의 부작용 코드는 반복되므로 멱등하게 쓴다([interrupt 사용 규칙](#interrupt-rules)).
- **`Command`의 다른 용도**: 노드 반환에서 `Command(update={"foo": "bar"}, goto="next_node")`로 **상태 갱신 + 다음 노드 선택**을 한 번에 한다(그래프 API 문서의 예). 재개용(`resume`)·상태 갱신(`update`)·이동(`goto`)을 구분해서 이해한다.
- **운영 팁(해석)**: 재개 요청은 외부 시스템(웹훅·버튼 클릭)에서 오므로 어느 `thread_id`의 무엇을 승인하는지 **요청에 ID를 실어** 보내고, 두 번 재개되는 중복 호출을 처리해야 한다([멱등](#idempotency)).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant 사람
    participant 앱
    participant 그래프
    그래프-->>앱: interrupts: 승인 요청
    앱-->>사람: 승인 화면
    사람->>앱: 승인
    앱->>그래프: invoke(Command(resume=True), thread_id)
    그래프->>그래프: interrupt() → True 반환, 이어서 실행
```
```mermaid
flowchart LR
    C["Command"] --> R["resume: 멈춘 interrupt 재개"]
    C --> U["update: 상태 갱신"]
    C --> G["goto: 다음 노드 지정"]
```

## 예시
```python
def my_node(state) -> Command[Literal["my_other_node"]]:
    return Command(update={"foo": "bar"}, goto="my_other_node")   # 갱신 + 이동

# 재개: 사람이 수정한 초안을 되돌려 줌
graph.invoke(Command(resume={"approved": True, "draft": "수정된 문구"}), config=config)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [interrupt() 함수](#interrupt-function) | 멈추는 쪽. Command(resume)은 재개하는 쪽 |
| `Command(goto/update)` | 노드 반환용 이동·갱신. 같은 클래스의 다른 인자 |
| 새 invoke | 새 입력으로 새 실행. 재개는 같은 thread의 저장 상태에서 이어감 |

## 더 읽을거리
- [LangGraph: Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — 재개 방법·여러 interrupt 매핑(직접 읽음).
- [LangGraph: Use the graph API — Command](https://docs.langchain.com/oss/python/langgraph/use-graph-api) — update+goto 예(직접 읽음).
