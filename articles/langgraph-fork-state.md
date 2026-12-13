# 상태 편집 후 갈래 만들기

> LangGraph에서 **과거 체크포인트의 상태를 `update_state`로 바꿔 새 체크포인트(갈래)를 만들고, 거기서 `invoke(None, 갈래_설정)`으로 이어 실행**하는 방법이다. 원래 이력은 지워지지 않고 새 가지가 생긴다.

## 쉽게 말하면
게임에서 3단계 저장 파일을 불러와 아이템 하나를 바꾼 뒤 거기서부터 다시 진행해 보는 것이다. 원래 저장 기록은 그대로 두고, "만약 이 아이템이 있었다면?"이라는 새 진행을 별도로 만든다.

## 자세히
(LangGraph 공식 문서 "Use time-travel"을 직접 읽었고, 코드는 LangGraph 1.3.3으로 이 루틴이 직접 실행했다. 인메모리 체크포인터 `InMemorySaver`를 썼다.)
- **절차(문서)**: ① `update_state(checkpoint.config, values=...)`로 새 갈래 체크포인트를 만들고 ② `invoke(None, fork_config)`로 이어 실행한다. `update_state`는 스레드를 **되돌리지 않는다.** 원래 이력은 그대로 남고 새 가지가 생긴다. `as_node`는 업데이트가 어느 노드에서 온 것으로 볼지 정하며(기본은 추론), 병렬 가지·새 스레드·건너뛰기 때는 명시하는 것이 좋다.
- **직접 실행한 그래프**: 상태 `{n, log}`, 노드 a(`n+1`) → b(`n×10`) → c(`n−3`). 처음 `n=1`로 실행하면 최종 `n=17`, `log=['a','b','c']`였고 **체크포인트 5개**가 쌓였다(시작 직전, a 전, b 전, c 전, 종료).
- **갈래 만들기(직접 실행)**: b 실행 직전(`next=('b',)`, `n=2`, `log=['a']`) 체크포인트에 `update_state(past.config, {"n": 100})`를 적용하고 `invoke(None, fork_cfg)`로 이어 실행했다. 결과 **`n=997`**(100×10−3), `log=['a','b','c']`. 바꾼 필드(`n`)만 새 값이 되고 바꾸지 않은 `log`는 해당 체크포인트의 값(`['a']`)에서 이어졌다.
- **이력 변화(직접 실행)**: 갈래 후 `get_state_history` 개수가 **5에서 8로** 늘었다(갈래 체크포인트 1 + 이어서 실행한 b·c 결과 2). 같은 스레드의 **최신 상태도 갈래의 결과(997)** 로 바뀌었다. 즉 같은 `thread_id`에서 가장 최근 가지가 "현재"가 된다. 원래 가지(최종 17)의 체크포인트는 이력에 남는다.
- **주의(문서 + 실행)**: 갈래 이후의 노드는 **다시 실행**된다. LLM 호출·API·인터럽트도 재실행되므로 부작용에 주의한다([리플레이 부작용](#replay-side-effects)). 서브그래프는 기본적으로 부모의 체크포인터를 쓰고 한 단계로 실행되므로 그 안쪽 시점으로는 갈 수 없다(`checkpointer=True`로 바꾸면 가능, 문서).

## 그림으로 보기
```mermaid
flowchart LR
  S["start"] --> A["a: n=2"] --> B["b: n=20"] --> C["c: n=17"]
  A -. update_state n=100 .-> F["갈래: n=100"]
  F --> FB["b: n=1000"] --> FC["c: n=997"]
```
```mermaid
sequenceDiagram
  participant U as 개발자
  participant G as 그래프
  U->>G: get_state_history(cfg)
  U->>G: update_state(과거 cfg, {n:100})
  G-->>U: 갈래 cfg
  U->>G: invoke(None, 갈래 cfg)
  G-->>U: 결과 n=997
```

## 예시
```python
hist = list(app.get_state_history(cfg))
past = [h for h in hist if h.next == ("b",)][0]
fork = app.update_state(past.config, {"n": 100})
app.invoke(None, fork)          # {'n': 997, 'log': ['a','b','c']}
```
- 활용: 에이전트가 3단계에서 잘못된 입력을 받았을 때 그 값을 바꿔 4단계 이후를 다시 돌려 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 리플레이 | 같은 상태로 과거 체크포인트부터 다시 실행 |
| 갈래(fork) | 상태를 바꿔 새 가지로 실행 |
| [상태 갈래 구조](#state-branching) | 체크포인트 체인이 갈라지는 구조 |
| [as_node](#langgraph-as-node) | 업데이트의 출처 노드를 정해 재개 지점을 결정 |

## 더 읽을거리
- [Use time-travel — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — 리플레이·갈래·주의점(직접 읽음)
