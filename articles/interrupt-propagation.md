# interrupt의 중첩 전파

> 서브그래프 안에서 `interrupt()`를 부르면 **부모 그래프의 호출 결과까지 중단이 올라온다.** 사람이 `Command(resume=...)`로 응답하면 중단된 **노드가 처음부터 다시 실행**되고 `interrupt()`가 응답 값을 돌려준다. 이미 끝난 앞 노드는 다시 실행되지 않는다.

## 쉽게 말하면
회사 부서(서브그래프) 안에서 "과장님 결재가 필요합니다" 메모가 나오면 전체 업무 흐름(부모)도 거기서 멈춘다. 결재가 나면 그 결재 단계 담당자는 업무를 **처음부터 다시 읽고** 이어서 처리하지만, 그 앞에 끝난 부서의 업무는 다시 하지 않는다.

## 자세히
(LangGraph 1.3.3, `InMemorySaver`로 이 루틴이 직접 실행했다. 시간 여행 중 인터럽트가 다시 걸린다는 설명은 공식 문서 "Use time-travel"을 직접 읽었다.)
- **직접 만든 그래프**: 부모 `pre(n+1) → sub → post`, 서브그래프 `ask`: `interrupt({"질문": "승인할까요?", "값": n})`를 부르고 응답이 `"yes"`면 `n`에 100을 더한다. 각 노드의 실행 횟수를 세었다.
- **1차 호출(`n=1`)**: 결과에 상태 키(`n`, `log`)와 함께 **`__interrupt__`**(값 `{'질문': '승인할까요?', '값': 2}`)가 담겨 돌아왔다. 즉 서브그래프 안의 인터럽트가 **부모의 `invoke` 결과로 올라왔다.** `get_state`로 보니 부모의 `next`는 `('sub',)`이고 `tasks`에 인터럽트가 걸린 `sub` 작업이 있었다. 실행 횟수는 `pre 1, ask 1, post 0`.
- **재개(`Command(resume="yes")`)**: 최종 `n=102`, `log=['pre','ask:yes','post']`. 실행 횟수는 **`pre 1, ask 2, post 1`** — `ask` 노드가 **처음부터 다시 실행**되었고(횟수 1→2), 앞의 `pre`는 다시 실행되지 않았다.
- **의미(직접 실행 + 일반 원칙)**
  1. `interrupt()` **앞에 있는 코드는 재개 때 다시 실행된다.** 그 노드 안에서 `interrupt()` 전에 하는 일(외부 호출·카운터 증가)은 중복된다. 인터럽트를 노드 맨 앞에 두거나 부작용을 인터럽트 뒤로 보낸다([리플레이 부작용](#replay-side-effects), [멱등 키](#idempotency-key)).
  2. 호출자(부모)는 `__interrupt__` 값을 읽어 사람에게 질문을 보여 주고, 응답을 같은 `thread_id`로 `Command(resume=...)`에 담아 보낸다.
  3. 시간 여행 중에는 인터럽트가 **항상 다시 걸린다**(공식 문서). 리플레이·갈래 후 인터럽트가 있던 노드가 다시 멈춘다.
- **한계**: 한 서브그래프 안의 인터럽트 하나만 실험했다. 여러 인터럽트·병렬 서브그래프의 순서는 확인하지 않았다([서브그래프 병렬 호출](#subgraph-parallel-namespace)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant P as 부모 그래프
  participant S as 서브그래프 ask
  U->>P: invoke(n=1)
  P->>S: pre 후 sub 진입
  S-->>P: interrupt(질문)
  P-->>U: __interrupt__ 반환
  U->>P: invoke(Command(resume="yes"))
  P->>S: ask 노드를 처음부터 재실행
  S-->>P: 응답으로 계속
  P-->>U: 최종 결과 n=102
```
```mermaid
flowchart TD
  R["재개"] --> A["pre: 재실행 안 됨"]
  R --> B["ask: 처음부터 재실행"]
  R --> C["post: 처음 실행"]
```

## 예시
```python
r = app.invoke({"n": 1, "log": []}, cfg)
print(r["__interrupt__"])                       # 질문 보여 주기
app.invoke(Command(resume="yes"), cfg)         # 같은 thread_id로 재개
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `interrupt()` | 실행 중에 멈추고 사람의 응답을 기다림 |
| `Command(resume=...)` | 멈춘 지점에 응답을 전달해 재개 |
| [리플레이](#replay-side-effects) | 과거 체크포인트부터 다시 실행 |
| [서브그래프 체크포인트 모드](#subgraph-checkpointer-modes) | 서브그래프 안쪽에 체크포인트가 있는지 |

## 더 읽을거리
- [Use time-travel — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — 시간 여행 중 인터럽트 재발생(직접 읽음)
