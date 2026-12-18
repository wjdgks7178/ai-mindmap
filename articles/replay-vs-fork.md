# 리플레이 vs 포크

> LangGraph의 **타임 트래블** 두 방식. **리플레이(replay)**는 과거 체크포인트에서 **같은 상태로 다시 실행**하고, **포크(fork)**는 과거 체크포인트의 **상태를 바꿔서 새 가지**를 만들어 실행한다. 둘 다 체크포인트 이후의 노드는 **실제로 다시 실행**된다 — 캐시에서 읽는 것이 아니다.

## 쉽게 말하면
게임의 **저장 지점**에서 다시 하기다. 리플레이는 같은 저장 지점에서 **같은 선택**으로 다시 해 보는 것(운이 다르면 결과가 다름), 포크는 저장 지점에서 **다른 아이템을 들고** 새 모험을 시작하는 것이다. 원래 기록은 그대로 남는다.

## 자세히
(LangGraph 문서 *Use time-travel*, 직접 읽음)
- **리플레이**: 과거 체크포인트의 설정으로 그래프를 `invoke`하면 그 지점부터 다시 실행한다. 체크포인트 **이전** 노드는 재실행되지 않고 **이후** 노드는 **LLM 호출·API 요청·interrupt를 포함해 다시** 실행되어 결과가 달라질 수 있다. 문서의 경고: 리플레이는 "캐시에서 읽는 것이 아니라 노드를 다시 실행"한다. 마지막 체크포인트(다음 노드 없음)에서 리플레이하면 아무 일도 안 일어난다.
  ```python
  history = list(graph.get_state_history(config))        # 최신순
  before_joke = next(s for s in history if s.next == ("write_joke",))
  graph.invoke(None, before_joke.config)                  # write_joke 재실행, generate_topic 은 안 함
  ```
- **포크**: 과거 체크포인트에 `update_state`로 값을 바꿔 **새 체크포인트(새 가지)**를 만들고 `invoke(None, fork_config)`로 이어 간다. **되감기가 아니라 가지 추가**이며 원래 이력은 보존된다.
  ```python
  fork_config = graph.update_state(before_joke.config, values={"topic": "chickens"})
  graph.invoke(None, fork_config)
  ```
- **`as_node`**: 기본적으로 어느 노드가 갱신했는지 추론한다. **병렬 가지**(마지막 노드를 알 수 없어 `InvalidUpdateError`), **이력 없는 새 스레드**(테스트), **앞으로 건너뛰기**(특정 노드가 이미 실행된 것처럼)에는 `as_node="generate_topic"`처럼 직접 지정한다.
- **언제 무엇을(해석)**: 비결정적 출력(LLM)의 변동을 보거나 일시적 오류를 재시도하려면 리플레이, "만약 주제가 달랐다면?" 같은 반사실 실험·잘못된 중간 상태 교정은 포크. 리플레이 시 부작용 반복은 [리플레이의 부작용](#side-effects-on-replay)을 본다.

## 그림으로 보기
```mermaid
flowchart LR
    C0["체크포인트 A"] --> C1["체크포인트 B<br/>write_joke 직전"] --> C2["체크포인트 C<br/>결과"]
    C1 -->|"리플레이: 같은 상태로 재실행"| C2b["새 실행 결과 (다를 수 있음)"]
    C1 -->|"포크: topic 수정 후 실행"| F["새 가지: 다른 결과"]
```
```mermaid
flowchart TD
    R["리플레이"] --> R1["체크포인트 이후 노드 재실행"]
    R --> R2["이전 노드는 재실행 안 함"]
    F["포크"] --> F1["update_state로 새 체크포인트"]
    F --> F2["원래 이력 보존"]
```

## 예시
고객 문의 에이전트가 3단계에서 엉뚱한 의도로 분류했다면: `get_state_history`로 3단계 직전 체크포인트를 찾아 `update_state(values={"intent": "환불"})`로 **포크**한 뒤 이어 실행해 올바른 흐름의 응답을 보고, 원래 실행 기록도 감사용으로 남긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [타임 트래블](#time-travel) | 두 기능을 아우르는 개념 |
| [get_state_history](#get-state-history) | 체크포인트를 찾는 도구 |
| git revert | 기록을 되돌림. 포크는 새 가지를 추가하며 원 기록 유지 |
| [체크포인터](#checkpointer) | 타임 트래블의 전제 |

## 더 읽을거리
- [LangGraph: Use time-travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — 리플레이·포크·as_node·주의점(직접 읽음).
