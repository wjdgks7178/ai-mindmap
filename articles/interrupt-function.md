# interrupt() 함수

> LangGraph에서 **노드 안의 원하는 지점에서 그래프 실행을 멈추고 사람(또는 외부)의 입력을 기다리게 하는 함수**. 상태는 체크포인터에 저장되고, 나중에 같은 `thread_id`로 값을 넣어 재개하면 그 값이 `interrupt()`의 반환값이 된다. 사람 승인·상태 편집·입력 검증 같은 HITL(사람 개입) 흐름의 기본 부품이다.

## 쉽게 말하면
**결재 도장을 받으러 서류를 잠깐 맡겨 두는** 일이다. 서류(그래프 상태)를 서랍에 잘 보관하고 직원은 다른 일을 하러 간다. 결재자가 도장을 찍어 돌려주면 정확히 멈춘 자리에서 이어서 일한다. 서랍(체크포인터)과 서류 번호(thread_id)가 없으면 찾을 수 없다.

## 자세히
(LangGraph 문서 *Interrupts*, 직접 읽음)
- **동작**: `interrupt(payload)`는 호출 지점에서 실행을 **멈추고** 체크포인터로 상태를 저장한다. 정적 중단점과 달리 **동적·조건부**로 쓸 수 있다.
- **필요한 것 세 가지**: ① **체크포인터** ② 설정의 **`thread_id`** ③ **JSON 직렬화 가능**한 payload(문자열·숫자·불리언·리스트·딕셔너리. 함수·클래스 인스턴스 금지).
- **payload 확인**: `version="v2"` 호출이면 `result.interrupts`, 기본 v1 invoke면 `result["__interrupt__"]`에 나타난다.
  ```python
  from langgraph.types import interrupt
  def approval_node(state):
      approved = interrupt("Do you approve this action?")   # 여기서 멈춤
      return {"approved": approved}                          # 재개 값이 approved 로 들어옴
  ```
- **재개**: 같은 `thread_id`와 `Command(resume=값)`로 다시 invoke하면 그 값이 `interrupt()`의 반환값이 된다([Command(resume)](#command-resume)).
- **규칙**: 재개 시 **노드가 처음부터 다시 실행**되므로 `interrupt()` 앞의 코드는 또 실행된다. 부작용이 있는 코드는 멱등으로 만들거나 `interrupt()` 뒤에 둔다([interrupt 사용 규칙](#interrupt-rules)).
- **대표 패턴**: ① 승인/거절: 중요 행동 전 멈추고 `Command(goto=…)`로 분기 ② 검토·편집: 생성물을 payload로 보여 주고 사람이 고친 값을 상태로 ③ **도구 안에서 interrupt**: 승인이 도구와 함께 이동하며 재개 값으로 도구 인자를 덮어쓸 수도 있음 ④ 입력 검증: 노드 호출당 한 번만 interrupt하고 오류는 상태에 담아 조건부 엣지로 되돌린다(`while True` 안의 interrupt는 재개 때 앞 반복이 재생되므로 피한다).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant 앱
    participant 그래프
    participant 체크포인터
    앱->>그래프: invoke(입력, thread_id)
    그래프->>그래프: 노드 실행 → interrupt(payload)
    그래프->>체크포인터: 상태 저장
    그래프-->>앱: result.interrupts (payload)
    앱->>그래프: invoke(Command(resume=값), 같은 thread_id)
    그래프->>그래프: interrupt() 가 값을 반환하며 이어서 실행
```
```mermaid
flowchart TD
    A["중요 행동 직전"] --> I["interrupt: 승인할까요?"]
    I -- True --> G["실행 노드로 goto"]
    I -- False --> X["취소 노드로 goto"]
```

## 예시
```python
from langgraph.types import Command, interrupt

def send_email_node(state):
    ok = interrupt({"action": "send_email", "to": state["to"], "body": state["draft"]})
    if not ok:
        return Command(goto="cancel")
    return Command(goto="send")

config = {"configurable": {"thread_id": "t-1"}}
r = graph.invoke({"to": "a@b.com", "draft": "안녕하세요"}, config=config, version="v2")
print(r.interrupts)                                   # 승인 요청 payload
graph.invoke(Command(resume=True), config=config, version="v2")   # 승인 후 재개
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정적 중단점 | 컴파일 때 정한 노드 전후에서만 멈춤. interrupt()는 코드 안에서 동적 |
| [Command(resume)](#command-resume) | 멈춘 그래프를 값과 함께 재개하는 쪽 |
| [체크포인터](#checkpointer) | interrupt가 작동하기 위한 상태 저장소 |
| [사람 개입(HITL)](#human-in-the-loop) | 개념. interrupt()는 LangGraph의 구현 수단 |

## 더 읽을거리
- [LangGraph: Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — interrupt()·재개·규칙·패턴(직접 읽음).
