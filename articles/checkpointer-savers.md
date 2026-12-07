# 체크포인터 저장소 선택

> LangGraph가 각 단계의 상태를 저장하는 체크포인터의 종류(InMemory·SQLite·Postgres)와 선택 기준: 얼마나 오래, 얼마나 안전하게 남겨야 하는가.

## 쉽게 말하면
게임의 세이브 방식과 같다. InMemory는 컴퓨터를 끄면 사라지는 임시 저장, SQLite는 내 컴퓨터 파일에 저장, Postgres는 여러 서버가 함께 쓰는 공용 서버 저장이다.

## 자세히
(`langgraph` 1.2.25, `langgraph-checkpoint` 4.3.2, `langgraph-checkpoint-sqlite`를 이 루틴에서 격리 venv에 설치해 직접 실행. Postgres는 실행하지 않음.)
- **직접 실행 결과**: `n`을 1 올리는 노드 하나짜리 그래프에 `thread_id="t1"`로 두 번 호출(`n=0`, 그다음 `n=10`).

| 저장소 | 실행 결과 |
|---|---|
| `InMemorySaver` | 같은 객체에서 상태 이력 6개, 최신 `{'n': 11}` |
| 새 `InMemorySaver` 객체 | 최신 상태 `{}` — **이력이 사라짐**(프로세스·객체가 바뀌면 소실) |
| `SqliteSaver`(파일 `ck.sqlite`, 연결을 닫고 다시 열기) | 최신 `{'n': 11}`, 이력 6개 그대로, 파일 크기 20,480바이트 |

  → InMemory는 개발·테스트용, SQLite는 단일 머신에서 재시작에도 살아남는 저장이다. 이력 6개는 입력 단계·노드 실행 단계 등 체크포인트가 여러 개 생기기 때문이다(실행 결과 관찰, 구성은 문서로 확인하지 않음).
- **선택 기준**(해석):
  - **InMemory**: 로컬 실험, 단위 테스트. 서버가 재시작되면 사라져도 되는 경우.
  - **SQLite**: 단일 서버·개인 도구·소규모 서비스. 파일 하나로 이력 보존. 동시 쓰기가 많거나 여러 서버라면 부적합.
  - **Postgres**: 여러 인스턴스가 같은 스레드를 이어 받는 운영 환경(공용 DB). 이 글에서는 실행하지 않았고 일반적 설명이다.
- **thread_id**: `config={"configurable":{"thread_id":"t1"}}`로 대화·작업 스레드를 구분한다. 같은 thread_id로 다시 호출하면 그 스레드의 상태를 이어 간다(실행에서 `n`이 0 → 11로 이어진 것은 두 번째 입력의 덮어쓰기가 아니라 이전 값 위에서 갱신이 일어난 결과이나 상태 병합 규칙은 이 글에서 따로 검증하지 않았다).
- **`check_same_thread=False`**: SqliteSaver를 위해 직접 연 sqlite 연결에 이 옵션을 줬다(실행 코드, 다중 스레드 안전성 이슈는 별도).
- 연관: [체크포인터](#checkpointer), [내구성 있는 실행](#durable-execution), [휴먼 인 더 루프](#human-in-the-loop).

## 그림으로 보기
```mermaid
flowchart LR
    G["그래프 실행"] --> C["체크포인터"]
    C --> M["InMemory: 프로세스 안"]
    C --> S["SQLite: 로컬 파일"]
    C --> P["Postgres: 공용 DB"]
```

```mermaid
flowchart TB
    Q{"재시작 후 이어가야 하나?"} -->|아니오| M2["InMemory"]
    Q -->|예, 단일 서버| S2["SQLite"]
    Q -->|예, 다중 서버| P2["Postgres"]
```

## 예시
```python
from langgraph.checkpoint.sqlite import SqliteSaver
conn = sqlite3.connect("ck.sqlite", check_same_thread=False)
app = graph.compile(checkpointer=SqliteSaver(conn))
app.invoke({"n": 0}, {"configurable": {"thread_id": "t1"}})
```
- 사람 승인 대기 중 서버가 재시작돼도 SQLite/Postgres면 이어서 재개 가능(휴먼 인 더 루프).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 체크포인터 | 그래프 상태의 시점별 저장 |
| 스토어(long-term memory) | 스레드를 넘는 장기 기억(다른 기능) |
| thread_id | 어느 대화·작업의 상태인가 |
| DB 백업 | 운영 데이터 복구, 이 기능과 다름 |

## 더 읽을거리
- [LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — 그래프 API와 영속성 개념(체크포인터 설명 페이지는 이 글에서 열지 않음)
