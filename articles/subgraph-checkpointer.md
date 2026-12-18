# 서브그래프 체크포인터

> LangGraph에서 **서브그래프를 `compile(checkpointer=…)`로 어떻게 컴파일하느냐**에 따라 상태가 남는 방식이 달라진다. 기본(`None`)은 **호출마다 새로 시작하되 부모의 체크포인터를 상속**, `True`는 같은 스레드에서 **호출 간 상태가 누적**, `False`는 **상태 저장 없는 함수 호출**이다.

## 쉽게 말하면
회사 **전담 팀(서브그래프)**에 일을 맡길 때의 세 가지 방식이다. ① 매번 새 팀원을 쓰되 회사 기록 시스템에는 남긴다(기본), ② 한 고객 건에 같은 팀이 계속 맡아 이전 대화를 기억한다(True), ③ 메모 없이 한 번 시키고 끝(False).

## 자세히
(LangGraph 문서 *Use subgraphs* — Subgraph persistence, 직접 읽음)
| 설정 | 모드 | 동작 |
|---|---|---|
| `None`(기본) | 호출 단위(per-invocation) | **부모 체크포인터 상속**. 매 호출은 **새로 시작**하지만 interrupt와 내구성 실행(durable execution) 사용 가능 |
| `True` | 스레드 단위(per-thread) | 같은 스레드의 **호출 간 상태가 누적**. 매 호출이 지난 끝에서 이어감 |
| `False` | 상태 없음(stateless) | 체크포인팅 없음. 일반 함수 호출처럼 동작하며 **interrupt·내구성 실행 불가** |
- 문서는 "**호출 단위가 대부분의 응용에 맞다**"고 한다. 이 기능들은 **부모 그래프가 체크포인터와 함께 컴파일**되어야 작동한다.
  ```python
  subgraph = builder.compile()                    # per-invocation
  subgraph = builder.compile(checkpointer=True)   # per-thread
  subgraph = builder.compile(checkpointer=False)  # stateless
  ```
- **interrupt**: 호출 단위·스레드 단위 서브그래프는 interrupt를 지원하고 멈춘 자리에서 재개한다. **stateless는 지원하지 않는다**.
- **서브그래프 상태 보기**: 부모에서 `graph.get_state(config, subgraphs=True)`(체크포인터 필요, 서브그래프가 **노드로 추가되었거나 노드 안에서 호출되어 정적으로 발견**될 때만 — **도구 안에서 호출하면 불가**). 호출 단위는 **현재 호출**의 상태(멈춰 있는 동안), 스레드 단위는 **누적 상태**, stateless는 없음. `.tasks[0].state`로 접근.
- **타임 트래블과의 관계**: 기본 모드에서 서브그래프는 부모의 한 슈퍼 스텝이라 부모 수준에서만 되돌릴 수 있고, 내부 체크포인트를 쓰려면 `checkpointer=True`가 필요하다([리플레이의 부작용](#side-effects-on-replay)).
- **선택 기준(해석)**: 상담 에이전트가 하위 "주문 조회" 서브그래프를 매번 독립적으로 쓰면 기본, 서브그래프가 **대화 맥락을 이어 가야** 하면(예: 장기 조사 에이전트) `True`, 순수 변환 단계는 `False`.

## 그림으로 보기
```mermaid
flowchart TD
    P["부모 그래프 + 체크포인터"] --> S{"서브그래프 checkpointer"}
    S -- "None" --> A["호출마다 새로 시작<br/>interrupt 가능"]
    S -- "True" --> B["스레드에 누적<br/>이전 호출 이어감"]
    S -- "False" --> C["상태 없음<br/>interrupt 불가"]
```
```mermaid
sequenceDiagram
    participant 부모
    participant 서브(True)
    부모->>서브(True): 호출 1 (상태 저장)
    부모->>서브(True): 호출 2 (호출 1의 상태에서 이어감)
```

## 예시
```python
research_sub = research_builder.compile(checkpointer=True)   # 같은 스레드에서 조사 맥락 유지
lookup_sub   = lookup_builder.compile()                      # 매번 독립적인 조회
parser_sub   = parser_builder.compile(checkpointer=False)    # 상태 없는 변환
parent = parent_builder.compile(checkpointer=InMemorySaver())
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [체크포인터](#checkpointer) | 상태 저장 장치 자체. 이 노드는 서브그래프에서의 설정 |
| [get_state_history](#get-state-history) | 이력 조회. 서브그래프 내부 이력은 `checkpointer=True`일 때 의미 |
| 스레드 | 대화·작업의 한 줄기. per-thread는 서브그래프 상태가 그 줄기에 붙음 |

## 더 읽을거리
- [LangGraph: Use subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs) — None/True/False 표, interrupt, 상태 조회(직접 읽음).
