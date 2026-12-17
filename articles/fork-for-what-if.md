# what-if 분석용 분기 (LangGraph fork)

> LangGraph에서 과거 체크포인트의 **상태 값을 바꿔 새 가지를 만들고 그 지점부터 다시 실행**해 "그때 다르게 했다면?"을 비교하는 디버깅 기법. 원래 기록은 그대로 남는다.

## 쉽게 말하면
게임의 세이브 파일에서 **"3번 저장 지점으로 돌아가 선택지를 바꿔 다시 해 보기"**다. 원래 진행 기록은 지워지지 않고, 새 분기가 따로 생겨 결과를 나란히 비교할 수 있다.

## 자세히
(LangGraph 문서 *Use time-travel*, 직접 읽음)
- **체크포인트 찾기**: `get_state_history`가 체크포인트를 **최신순**으로 돌려준다. 각 항목의 `next`는 다음에 실행될 노드, `config['configurable']['checkpoint_id']`는 체크포인트 식별자.
- **replay(재생) vs fork(분기)**
  - **replay**: 이전 체크포인트의 config와 입력 `None`으로 `invoke`하면 그 지점부터 다시 실행. 문서 예에서는 `write_joke`만 다시 돌고 `generate_topic`은 다시 돌지 않는다. 마지막 체크포인트에서 replay하면 아무 일도 안 일어난다.
  - **fork**: 이전 체크포인트 config에 **`update_state`로 값을 바꿔 새 분기**를 만든 뒤 `invoke(None, 새 config)`로 이어서 실행. 문서 예는 주제를 "chickens"로 바꿔 새 농담을 얻는다. **원래 히스토리는 유지**되고 `update_state`가 스레드를 되감지는 않는다.
- **`as_node`**: `update_state`가 "어느 노드가 낸 값처럼" 적용할지 정한다 — 실행은 그 노드의 **다음 노드**에서 재개. 병렬 가지, 새 스레드(테스트), 건너뛰기에서는 명시 필요.
- **무엇이 다시 실행되나**: 체크포인트 **이전 노드는 저장된 결과를 쓰므로 재실행하지 않고**, 이후 노드는 LLM 호출·API 요청·`interrupt`를 포함해 **다시 실행**된다 → 결과가 달라질 수 있다.
- **주의**: ① 비결정성(같은 입력이라도 LLM·API 출력이 다름) ② 체크포인트 이후의 `interrupt()`는 다시 멈추므로 새 `Command(resume=...)` 필요(문서의 Alice/Bob 예에서 분기 실행은 다른 답을 받음) ③ **서브그래프**는 기본적으로 부모 체크포인터를 상속하고 한 스텝으로 취급되어 그 이전 지점으로만 이동 가능 — 서브그래프 `checkpointer=True`로 내부 스텝 사이 분기 가능(`get_state(subgraphs=True)`).
- 활용(해석): 에이전트가 틀린 도구 인자를 낸 지점에서 인자만 고쳐 이어 실행해 보거나, 프롬프트 상태를 바꿔 결과 차이를 비교한다.

## 그림으로 보기
```mermaid
flowchart LR
    C0["체크포인트 1"] --> C1["체크포인트 2: 주제=고양이"] --> C2["체크포인트 3: 농담 생성"]
    C1 -->|"update_state: 주제=닭"| F1["새 분기 체크포인트"] --> F2["새 농담"]
```
```mermaid
flowchart TD
    A["get_state_history로 체크포인트 선택"] --> B["update_state로 값 수정"] --> C["invoke(None, 새 config)"] --> D["이후 노드만 재실행"] --> E["원래 가지와 결과 비교"]
```

## 예시
```python
history = list(graph.get_state_history(config))
cp = next(s for s in history if s.next == ("write_joke",))
fork_config = graph.update_state(cp.config, {"topic": "chickens"})
result = graph.invoke(None, fork_config)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [time travel](#time-travel) | 상위 개념(replay+fork) |
| replay | 값을 안 바꾸고 다시 실행 |
| fork | 값을 바꿔 새 가지 생성 |
| [체크포인터](#checkpointer) | 상태를 저장하는 장치. 분기의 전제 |

## 더 읽을거리
- [Use time-travel (LangGraph 문서)](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — get_state_history, update_state, as_node, 주의점(직접 읽음).
