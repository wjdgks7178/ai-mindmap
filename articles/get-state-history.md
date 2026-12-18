# get_state_history

> LangGraph의 **`graph.get_state_history(config)`**는 한 스레드에 저장된 **체크포인트(상태 스냅샷) 목록을 최신순으로** 돌려준다. 각 항목의 `next`(다음에 실행될 노드)와 `config`(`checkpoint_id` 포함)로 **되돌아갈 지점을 찾아** 리플레이·포크에 쓴다.

## 쉽게 말하면
게임의 **저장 슬롯 목록**이다. 최신 저장부터 오래된 저장까지 나열되고, 각 슬롯에는 "다음에 갈 곳"이 적혀 있다. 원하는 슬롯을 골라 거기서 다시 시작(리플레이)하거나 아이템을 바꿔 시작(포크)한다.

## 자세히
(LangGraph 문서 *Use time-travel*, 직접 읽음)
- **호출**: `history = list(graph.get_state_history(config))` — `config`는 `{"configurable": {"thread_id": "…"}}`. 결과는 **역시간순(최신 먼저)**이다.
- **각 항목**: `next`(그 체크포인트 다음에 실행될 노드들의 튜플)와 `config`(다시 실행할 때 쓰는 설정, **`checkpoint_id` 포함**). 상태 값(`values`)도 함께 볼 수 있다(해석: 상태 스냅샷 객체의 일반 속성).
- **지점 찾기**: `next`로 거른다.
  ```python
  before_joke = next(s for s in history if s.next == ("write_joke",))
  ```
  `write_joke` 직전의 체크포인트를 고른다. 이 `before_joke.config`를 `invoke(None, …)`에 넣으면 **리플레이**, `update_state(before_joke.config, values=…)`에 넣으면 **포크**([리플레이 vs 포크](#replay-vs-fork)).
- **끝 체크포인트**: 마지막 체크포인트(`next`가 비어 있음)에서 리플레이하면 아무 일도 일어나지 않는다.
- **서브그래프**: 서브그래프를 `checkpointer=True`로 컴파일하면 내부 체크포인트도 생기며 `get_state(config, subgraphs=True)`로 그 설정을 얻는다.
- **쓰임(해석)**: 디버깅(어느 단계에서 상태가 틀어졌나), 감사(상태 변천사), 사용자에게 "이전 단계로 돌아가기" 기능 제공, 평가 시 특정 지점 재현.
- **주의(해석)**: 이력은 **체크포인터가 저장한 만큼만** 있다. 이력이 길어지면 저장소 용량·조회 비용이 늘어나므로 보관 정책(오래된 스레드 삭제)을 정한다.

## 그림으로 보기
```mermaid
flowchart TD
    G["get_state_history(config)"] --> L["체크포인트 목록 최신순"]
    L --> F["next로 원하는 지점 선택"]
    F --> R["config로 invoke → 리플레이"]
    F --> K["update_state → 포크"]
```
```mermaid
flowchart LR
    C3["최신: next=()"] --> C2["next=(write_joke,)"] --> C1["next=(generate_topic,)"] --> C0["시작"]
```

## 예시
```python
config = {"configurable": {"thread_id": "t-7"}}
for s in graph.get_state_history(config):
    print(s.config["configurable"]["checkpoint_id"], s.next, list(s.values.keys()))
```
출력의 `next`를 보고 "분류 노드 직전" 체크포인트를 골라 잘못된 분류를 수정해 포크한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `graph.get_state(config)` | 현재(최신) 상태 하나. history는 전체 목록 |
| [체크포인터](#checkpointer) | 이력을 저장하는 장치 |
| 로그 | 실행 기록 텍스트. 상태 이력은 재실행 가능한 스냅샷 |

## 더 읽을거리
- [LangGraph: Use time-travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — `get_state_history` 사용과 `next` 거르기(직접 읽음).
