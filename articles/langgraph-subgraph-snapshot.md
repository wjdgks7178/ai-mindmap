# 서브그래프 스냅샷 조회

> LangGraph에서 `get_state(config, subgraphs=True)`를 부르면 부모 스냅샷의 `tasks[].state`에 **서브그래프의 상태 스냅샷**이 붙어 나온다. 직접 실행해 보니, 과거 부모 체크포인트로 조회해도 서브그래프 쪽 값은 **그 시점이 아니라 서브그래프의 최신 상태**로 보였다.

## 쉽게 말하면
회사 전체 일지의 3월 기록을 펼쳐 "3번 부서는 지금 어떻게 돼 있나"를 눌렀더니, 3월 기준이 아니라 **오늘 기준**의 3번 부서 현황이 나오는 것과 비슷하다. 부모의 과거 시점과 서브그래프 상태가 항상 같은 시점으로 맞춰진다고 가정하면 안 된다.

## 자세히
(LangGraph 1.3.3, `InMemorySaver`로 이 루틴이 직접 실행했다. 서브그래프의 시간 여행 제약은 공식 문서 "Use time-travel"에서 직접 읽었다.)
- **실험 그래프**: 부모 `pre(n+10) → sub → post(n−1)`, 서브그래프 `s1(n+1) → s2(n×2)`. `n=1`로 끝까지 실행한 뒤, 부모 이력에서 `next == ('sub',)`인 과거 체크포인트(부모 값 `n=11`, 서브그래프 진입 직전)를 골라 `get_state(그_설정, subgraphs=True)`를 불렀다.
- **직접 확인한 결과**
  - 부모 스냅샷: `values = {'n': 11}`, `next = ('sub',)`.
  - `tasks[0].name = 'sub'`, **`tasks[0].state.values = {'n': 24}`**, `state.next = ()`.
  - `tasks[0].state.config['configurable']`의 키: `thread_id`, `checkpoint_ns`, `checkpoint_id`, `checkpoint_map`.
- **읽는 법**: 부모는 "서브그래프에 들어가기 직전(n=11)"인데 서브그래프 스냅샷은 **이미 실행을 마친 값(n=24, 대기 노드 없음)** 이다. 즉 **기본(부모 체크포인터 상속) 모드에서는 이 조회가 과거 시점의 서브그래프 상태를 복원해 주지 않았다**고 읽힌다(이 한 실험에서의 관찰이며, 모든 설정에서 그렇다고 단정하지 않는다).
- **문서와의 연결**: 서브그래프는 기본적으로 부모의 체크포인터를 상속해 **한 단계로 실행**되며 **그 앞 시점으로만** 시간 여행할 수 있다(문서). `checkpointer=True`면 안쪽 시점으로 갈 수 있다고 한다([서브그래프 체크포인트 모드](#subgraph-checkpointer-modes)). 이 실험은 그 차이를 확인하지 못했다.
- **쓰는 법(일반 원칙)**: 서브그래프 내부 값을 **디버깅 용도로 대략 확인**할 때 `subgraphs=True`를 쓰되, 과거 시점의 정확한 서브그래프 상태가 필요하면 서브그래프를 `checkpointer=True`로 만들고 별도로 검증한다. 감사·재현이 목적이면 서브그래프 결과를 **부모 상태에 명시적으로 올려** 기록해 두는 편이 안전하다.

## 그림으로 보기
```mermaid
flowchart LR
  P["부모 체크포인트: sub 직전 n=11"] --> Q["get_state(subgraphs=True)"]
  Q --> T["tasks[0].state: n=24(완료 후 값)"]
```
```mermaid
flowchart TD
  A["과거 부모 시점"] -.-> B["서브그래프 스냅샷은 최신 상태일 수 있음"]
  B --> C["필요하면 부모 상태에 결과를 올려 기록"]
```

## 예시
```python
past = [h for h in app.get_state_history(cfg) if h.next == ("sub",)][0]
st = app.get_state(past.config, subgraphs=True)
print(st.values, st.tasks[0].state.values)   # {'n': 11} {'n': 24}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 부모 스냅샷 | 부모 그래프의 그 시점 상태 |
| 서브그래프 스냅샷(`tasks[].state`) | 서브그래프 상태(이 실험에서는 최신 값) |
| [서브그래프 체크포인트 모드](#subgraph-checkpointer-modes) | 서브그래프 안쪽 체크포인트 보유 여부 |
| [상태 편집 후 갈래 만들기](#langgraph-fork-state) | 과거 체크포인트에서 새 가지 실행 |

## 더 읽을거리
- [Use time-travel — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — 서브그래프의 시간 여행 제약(직접 읽음)
