# PostgresSaver

> LangGraph의 **운영용 체크포인트 저장소**다. 그래프 실행의 단계별 상태를 PostgreSQL에 저장해, 서버를 재시작해도 대화·실행을 `thread_id`로 이어 갈 수 있게 한다.

## 쉽게 말하면
게임 세이브 파일을 "PC 메모장"이 아니라 "회사 공용 서버"에 두는 것이다. 메모리 저장(InMemorySaver)은 컴퓨터를 끄면 사라지지만, DB에 두면 서버가 바뀌어도, 여러 사람이 접속해도 이어서 플레이한다.

## 자세히
(출처: LangGraph 공식 문서 persistence, 2026-12-03 확인. 연결 옵션 등 세부는 별도 Checkpointers 가이드를 봐야 하며 이 페이지에는 없었다.)
- **저장소 선택지**: `InMemorySaver`(RAM, 재시작하면 소실, 실험용) / `SqliteSaver`(로컬 파일, 개발용) / `PostgresSaver`와 비동기판 `AsyncPostgresSaver`(운영용).
- **준비**: `PostgresSaver.from_conn_string("postgresql://...")`로 만들고 **`setup()`을 한 번 호출**하면 테이블과 인덱스가 생긴다. (패키지: `langgraph-checkpoint-postgres`)
- **사용**: `graph = builder.compile(checkpointer=checkpointer, store=store)` 후 호출마다 `{"configurable": {"thread_id": "thread-1"}}`를 넘긴다. 같은 thread_id면 이어서, 다르면 새 대화.
- **thread_id는 255자 미만**: Postgres에서 더 길면 DB 오류. UUID 기반이 안전하다.
- **데이터가 계속 쌓인다**: 긴 대화는 체크포인트가 누적되므로 오래된 것을 주기적으로 지우는 작업(예: 며칠 지난 것 삭제 cron)을 둔다 → [체크포인트 정리 작업](#checkpoint-pruning-job).
- 체크포인트에는 대화 내용·개인정보가 들어갈 수 있어 보존 기간과 접근 권한을 정한다 → [데이터 최소화](#data-minimization).

## 그림으로 보기
```mermaid
flowchart LR
  G["그래프 실행"] -->|"단계마다 저장"| CP["PostgresSaver"]
  CP --> DB[("PostgreSQL<br/>checkpoints 테이블")]
  R["서버 재시작"] -->|"thread_id로 복구"| CP
```
```mermaid
flowchart TD
  I["InMemorySaver<br/>실험·재시작 시 소실"] --> S["SqliteSaver<br/>로컬 개발"]
  S --> P["PostgresSaver<br/>운영·다중 서버"]
```

## 예시
```python
from langgraph.checkpoint.postgres import PostgresSaver
cp = PostgresSaver.from_conn_string("postgresql://user:pw@host/db")
cp.setup()  # 최초 1회: 테이블 생성
graph = builder.compile(checkpointer=cp)
graph.invoke({"messages":[{"role":"user","content":"안녕, 나는 민수야"}]},
             {"configurable":{"thread_id":"cs-2026-0001"}})
```
고객 상담 챗봇에서 사용자가 다음 날 돌아와도 같은 thread_id로 맥락을 잇는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 체크포인터(PostgresSaver) | **한 스레드 안**의 단계별 상태 저장 |
| Store(장기 메모리) | 스레드를 가로지르는 사용자 기억 |
| InMemorySaver | 프로세스가 죽으면 사라짐 |
| [체크포인터 백엔드](#checkpointer-backends) | 선택지 전체 비교 |
| [what-if 디버깅](#what-if-debugging) | 저장된 체크포인트로 되돌려 재실행 |

## 더 읽을거리
- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — 체크포인터 종류와 PostgresSaver 설정(열어서 확인).
