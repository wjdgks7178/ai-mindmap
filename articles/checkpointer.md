# 체크포인트와 상태 저장

> 체크포인터는 에이전트가 한 단계씩 진행할 때마다 **상태를 저장소에 기록**하는 장치다. 대화를 이어 가고, 사람이 승인할 때까지 멈췄다 재개하고, 실패한 자리에서 다시 시작하게 해 준다. LangGraph에서는 그래프를 컴파일할 때 붙인다.

## 쉽게 말하면
게임의 **세이브 파일**이다. 한 판이 끝날 때만이 아니라 한 단계마다 자동 저장되므로, 전원이 나가도 마지막 저장 지점부터 다시 한다. 세이브 슬롯 이름이 `thread_id`라서, 슬롯이 다르면 서로 다른 대화로 취급한다.

## 자세히
LangGraph Persistence 문서 기준(2026-12 확인):
- **사용법**: `graph = builder.compile(checkpointer=InMemorySaver())` 후 호출 때 `{"configurable": {"thread_id": "thread-1"}}`를 넘긴다. 같은 thread_id로 부르면 이전 상태에서 이어진다.
- **구현체**: `InMemorySaver`(RAM, 재시작하면 소실 → 테스트용) / `SqliteSaver`(로컬 파일, 개발용) / `PostgresSaver`·`AsyncPostgresSaver`(운영용, `setup()`으로 테이블 생성).
- **가능해지는 것**: 대화 연속성, [사람 개입(human-in-the-loop)](#human-in-the-loop)의 일시정지·재개, [타임트래블](#time-travel), 장애 복구.
- **주의**: Postgres에서 `thread_id`는 255자 미만. 긴 대화는 체크포인트가 계속 쌓이므로 주기적으로 정리한다(문서).
- **스레드 범위(단기 기억)**: 체크포인트는 한 스레드 안의 기억이다. 스레드를 넘나드는 장기 기억은 별도 저장소 개념이다([상태 vs 기억](#state-vs-memory)).
- 상세 API(`get_state_history`, StateSnapshot)는 별도 문서에 있고 이 글에서는 확인하지 못했다. 관련 글: [상태 스냅샷](#langgraph-state-snapshot).

## 그림으로 보기
```mermaid
flowchart LR
  I["입력"] --> N1["노드1"]
  N1 --> C1[("체크포인트 1")]
  C1 --> N2["노드2"]
  N2 --> C2[("체크포인트 2")]
  C2 --> N3["노드3"]
  N3 --> C3[("체크포인트 3")]
```
```mermaid
sequenceDiagram
  participant U as 사용자
  participant G as 그래프
  participant S as 저장소
  U->>G: 호출 thread-1
  G->>S: 단계마다 저장
  G-->>U: 승인 필요하여 중단
  U->>G: 같은 thread-1로 재개
  G->>S: 마지막 체크포인트 로드
  G-->>U: 이어서 완료
```

## 예시
```python
from langgraph.checkpoint.memory import InMemorySaver
graph = builder.compile(checkpointer=InMemorySaver())
cfg = {"configurable": {"thread_id": "t1"}}
graph.invoke({"messages": [{"role":"user","content":"내 이름은 밥이야"}]}, cfg)
graph.invoke({"messages": [{"role":"user","content":"내 이름이 뭐지?"}]}, cfg)  # 기억함
```
운영에서는 `InMemorySaver` 대신 `PostgresSaver`로 바꿔 서버를 재시작해도 대화가 남게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 체크포인터 | 단계마다 상태를 저장하는 장치 |
| [내구 실행](#langgraph-durable-execution) | 체크포인트를 바탕으로 실패 후 이어 달리는 성질 |
| 장기 기억(Store) | 스레드를 넘어 공유되는 기억 |
| [리듀서](#langgraph-reducers) | 저장할 상태를 합치는 규칙 |

## 더 읽을거리
- [LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — 체크포인터 종류와 thread_id(열어 확인)
