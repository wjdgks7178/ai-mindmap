# 비동기 체크포인터 (AsyncSqliteSaver 등)

> `ainvoke`·`astream`처럼 **비동기(async)로 그래프를 돌릴 때는 비동기용 체크포인터**(`AsyncSqliteSaver`, `AsyncPostgresSaver` 등)를 써야 한다. 동기용 체크포인터(`SqliteSaver`)는 비동기 호출에서 오류가 난다.

## 쉽게 말하면
식당 주방이 여러 주문을 동시에 처리하는데(비동기), 주문서를 한 장씩 도장 찍어 처리하는 사무원(동기 저장소) 한 명에게만 몰리면 줄이 서거나 아예 처리가 안 된다. 동시에 일하는 주방에는 동시에 일할 수 있는 접수 창구(비동기 저장소)가 필요하다.

## 자세히
(확인: 이 루틴에서 `langgraph` 1.3.6, `langgraph-checkpoint-sqlite` 3.2.0, `aiosqlite` 0.22.1(Python 3.13, 격리 venv)을 직접 설치해 실행. 외부 DB·LLM 호출 없음. 2026-12-29.)
- **비동기 체크포인터**: `AsyncSqliteSaver.from_conn_string(경로)`를 `async with`로 열어 `compile(checkpointer=...)`에 넘기고 `ainvoke`로 실행한다. 상태 조회도 `aget_state`, `aget_state_history`처럼 `a`가 붙은 비동기 메서드를 쓴다.
- **직접 실행 1 (동시 실행)**: 0.2초 `await asyncio.sleep`이 든 노드로 스레드 ID가 다른 실행 5개를 `asyncio.gather`로 동시에 돌렸더니 **총 0.22초**가 걸렸다(순차 실행이면 약 1초). 체크포인트 저장이 이벤트 루프를 막지 않았다. 결과 `{'log': ['slow','sync']}`.
- **직접 실행 2 (상태 조회)**: `aget_state`가 `{'log': ['slow','sync']}`를 돌려줬고, 한 번의 실행(노드 2개)에서 `aget_state_history`는 4개의 체크포인트를 돌려줬다(시작 입력·`slow` 후·`sync` 후 등 단계별 스냅샷).
- **직접 실행 3 (잘못 섞기)**: 동기 `SqliteSaver`를 붙이고 `ainvoke`를 부르면 `NotImplementedError: The SqliteSaver does not support async methods. Consider using AsyncSqliteSaver instead.`가 났다. 즉 **동기/비동기 짝을 맞춰야 한다**. 비동기용 패키지는 `aiosqlite`가 필요하다는 안내도 출력됐다.
- **운영 선택(해석)**: 서버가 비동기 프레임워크(FastAPI 등)면 `AsyncPostgresSaver`처럼 비동기 DB 드라이버 기반을 쓰는 것이 자연스럽다. SQLite는 개발·단일 프로세스용이다([체크포인터 저장소 선택](#checkpointer-backends)).
- **주의**: 노드 함수도 `async def`일 때 비동기 이점이 크다. 동기 노드는 스레드 풀에서 돌며 이벤트 루프를 막지는 않지만 한계가 있다(해석).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 앱 as 비동기 앱
  participant 그래프
  participant 저장소 as AsyncSqliteSaver
  앱->>그래프: ainvoke(thread t1)
  그래프->>저장소: 체크포인트 저장 (await)
  앱->>그래프: ainvoke(thread t2) 동시에
  그래프->>저장소: 체크포인트 저장 (await)
  저장소-->>그래프: 완료
  그래프-->>앱: 결과
```
```mermaid
flowchart TD
  A["ainvoke / astream"] --> B{"체크포인터 종류"}
  B -->|"비동기용 Async*Saver"| OK["정상 동작"]
  B -->|"동기용 SqliteSaver"| ERR["NotImplementedError"]
```

## 예시
```python
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

async with AsyncSqliteSaver.from_conn_string("state.db") as cp:
    app = builder.compile(checkpointer=cp)
    out = await app.ainvoke({"log": []}, {"configurable": {"thread_id": "t1"}})
    snap = await app.aget_state({"configurable": {"thread_id": "t1"}})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `SqliteSaver` | 동기 전용 |
| `AsyncSqliteSaver` | `ainvoke`·`aget_state`용(aiosqlite 필요) |
| `InMemorySaver` | 개발용, 프로세스 종료 시 소멸 |
| [체크포인터 저장소 선택](#checkpointer-backends) | 어떤 DB를 쓸지 |

## 더 읽을거리
- [LangGraph 문서: Persistence](https://langchain-ai.github.io/langgraph/concepts/persistence/) — 체크포인터 개념(페이지는 열지 못했고, 동작은 직접 실행으로 검증).
