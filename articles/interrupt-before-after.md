# interrupt_before / interrupt_after

> LangGraph에서 **컴파일 시(또는 호출 시)** 노드 이름을 지정해 그 노드 **실행 전/후에 정적으로 멈추는** 중단점. 디버깅용 브레이크포인트에 가깝다.

## 쉽게 말하면
코드 디버거의 브레이크포인트처럼 "이 노드 직전에 멈춰라"를 미리 박아 두는 것이다. 반대로 `interrupt()`는 코드 안에서 필요한 순간에 동적으로 질문하며 멈추는 방식이다.

## 자세히
(LangGraph 공식 문서 *Interrupts*, 직접 읽음)
- **사용법**: `interrupt_before=["node"]`, `interrupt_after=[...]`를 컴파일 시 또는 각 `invoke`에서 지정한다. 재개는 `invoke(None, config=config)`로 하며, 체크포인터와 `thread_id`가 필요하다.
- **공식 입장**: 이 정적 중단점은 **휴먼 인 더 루프(HITL) 워크플로에는 권장되지 않는다.** HITL에는 노드 안에서 `interrupt()`를 쓴다.
- **차이**
  | | 정적 중단점 | `interrupt()` |
  |---|---|---|
  | 지정 위치 | 컴파일/호출 인자 | 노드 코드 안 |
  | 사람에게 보낼 값 | 상태를 직접 확인 | 페이로드를 전달하고 응답을 받음 |
  | 용도 | 디버깅·단계별 검사 | 승인·편집·질문 |
  | 재개 | `invoke(None, ...)` | `Command(resume=...)` |
- **언제 쓰나(해석)**: 새 그래프를 개발할 때 특정 노드 전후의 상태를 사람이 보고 싶을 때, 단계별 실행 확인, 테스트. 운영에서 사람 승인은 `interrupt()`와 [HITL 패턴](#hitl-approval-patterns)으로.
- **주의**: 체크포인터가 없으면 멈추고 이어 갈 수 없다. 운영에선 영속 체크포인터를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    A["노드 A"] --> B["노드 B"]
    B --> C["노드 C"]
    S1["interrupt_before=B"] -.->|"B 실행 전 멈춤"| B
    S2["interrupt_after=B"] -.->|"B 실행 후 멈춤"| B
```
```mermaid
flowchart TD
    D["디버깅·단계 검사"] --> St["정적 중단점"]
    H["승인·편집·질문"] --> Dy["interrupt() 동적 중단"]
```

## 예시
```python
graph = builder.compile(checkpointer=saver, interrupt_before=["tools"])
graph.invoke(inputs, config)          # tools 노드 직전에서 멈춤
state = graph.get_state(config)       # 상태 확인
graph.invoke(None, config)            # 이어서 실행
```
- 교육 포인트: 에이전트가 도구를 호출하기 직전에 사람이 점검하는 흐름을 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정적 중단점 | 디버깅용 |
| [interrupt()](#langgraph-interrupt) | HITL용 동적 중단 |
| [체크포인터](#langgraph-checkpointer) | 멈춘 상태를 저장하는 전제 |
| [HITL 승인 패턴](#hitl-approval-patterns) | interrupt 설계 모음 |

## 더 읽을거리
- [Interrupts (LangGraph)](https://docs.langchain.com/oss/python/langgraph/interrupts) — 정적 중단점 안내(직접 읽음).
