# WAL 논리 디코딩

> PostgreSQL이 **쓰기 선행 로그(WAL)**에 적어 둔 저장소 수준 기록을 **"어느 표의 어떤 행이 삽입·수정·삭제됐다"는 응용 수준 변경 이벤트**로 읽어 주는 기능이다. 변경 데이터 캡처(CDC) 도구의 바탕이다.

## 쉽게 말하면
은행 창구의 모든 거래를 장부(WAL)에 순서대로 적는데, 이 장부는 원래 금고 속 서랍 번호로 쓰여 있어 읽기 어렵다. 논리 디코딩은 이 장부를 "홍길동 계좌에 100원 입금" 같은 **사람이 읽을 수 있는 거래 내역**으로 번역해 주는 번역가다. 번역된 내역을 다른 시스템(검색 인덱스, 벡터 DB)이 받아 따라 한다.

## 자세히
(PostgreSQL 공식 문서 "Logical Decoding" 설명과 예제 페이지를 직접 읽음. 두 페이지 모두 `current` 버전이다.)
- **정의**: 표의 **지속적인 변경**을 내부 저장 상태를 몰라도 읽을 수 있는 형식으로 추출한다. WAL을 튜플 흐름이나 SQL 문 같은 응용 수준 형태로 디코딩한다.
- **조건**: `wal_level = logical`이거나, `wal_level = replica`이면서 논리 복제 슬롯이 하나 이상 있을 때 쓸 수 있다. `SHOW effective_wal_level;`가 `logical`이면 활성 상태다.
- **복제 슬롯**: 한 데이터베이스의 변경을 이름 붙여 흘려 주는 흐름으로, 연결과 무관하게 유지되고 충돌에도 안전하다. 한 번에 소비자는 하나.
- **출력 플러그인**: WAL의 내부 표현을 소비자가 원하는 형식으로 바꾼다. `test_decoding`이 예제용 내장 플러그인.
- **내보낸 스냅샷**: 스트리밍 복제 인터페이스로 슬롯을 만들면 슬롯 생성 시점의 DB 상태를 보여 주는 스냅샷을 내보내서, **일관된 초기 데이터 복사** 후 그 시점 이후의 변경을 이어 받을 수 있다(`SET TRANSACTION SNAPSHOT`).
- **무엇이 잡히나**: 데이터베이스 표의 **모든 지속적 변경**. 예제에서 `CREATE TABLE`은 변경 기록을 만들지 않았다(**DDL은 복제되지 않음**).
- **예제(공식 예제 페이지)**: 슬롯 생성 `pg_create_logical_replication_slot('regression_slot', 'test_decoding', ...)` → 트랜잭션 INSERT 후 `pg_logical_slot_get_changes`가 `BEGIN 10298`, `table public.data: INSERT: id[integer]:1 data[text]:'1'`, `COMMIT 10298`을 돌려준다. `get_changes`는 변경을 **소비**하므로 다시 호출하면 0행이고, 소비하지 않고 보려면 `peek_changes`. 예제에는 UPDATE·DELETE 출력이 없다.
- **주의(공식 문서)**: ① **슬롯은 WAL과 카탈로그 행을 붙잡는다.** 소비자가 없어도 VACUUM이 지우지 못해 디스크를 먹고 극단적으로는 트랜잭션 ID 순환 방지를 위해 서버가 멈출 수 있으니 안 쓰는 슬롯은 지운다. ② **충돌 뒤에는 최소 한 번 전달(at-least-once)**: 슬롯 위치는 체크포인트에서만 저장돼 같은 변경이 다시 올 수 있으므로 마지막 LSN을 기록하거나 복제 기점(origin)으로 중복을 처리한다. ③ 대기(standby) 서버의 슬롯은 `hot_standby_feedback`과 물리 슬롯이 필요하고, ④ 장애 조치에는 `failover` 플래그, `sync_replication_slots = on` 등 명시적 설정이 필요하며, ⑤ 대기 서버를 승격하기 전에 구독을 비활성화하라고 한다.
- **검색·벡터 DB 동기화와의 관계(해석)**: 앱이 두 곳에 직접 쓰는 [이중 쓰기](#dual-write-pattern) 대신 DB 한 곳에만 쓰고 이 로그를 읽어 검색 인덱스·벡터 DB를 갱신하면, 변경 순서가 하나로 정해진다. 중복 전달이 올 수 있으니 [멱등 upsert](#idempotent-upsert)와 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  W["앱의 쓰기"] --> DB["PostgreSQL 표"]
  DB --> WAL["WAL(저장소 수준 로그)"]
  WAL --> LD["논리 디코딩<br/>슬롯 + 출력 플러그인"]
  LD --> EV["행 단위 변경 이벤트"]
  EV --> IDX["검색 인덱스·벡터 DB"]
```
```mermaid
sequenceDiagram
  participant App as 앱
  participant PG as PostgreSQL
  participant C as 소비자
  App->>PG: BEGIN; INSERT; COMMIT
  C->>PG: pg_logical_slot_get_changes
  PG-->>C: BEGIN / INSERT 행 / COMMIT
```

## 예시
```sql
SELECT * FROM pg_create_logical_replication_slot('demo_slot', 'test_decoding');
INSERT INTO accounts VALUES (1, 100);
SELECT * FROM pg_logical_slot_get_changes('demo_slot', NULL, NULL);
SELECT pg_drop_replication_slot('demo_slot');   -- 다 쓰면 반드시 삭제
```
- 업무 장면: 주문 DB의 변경을 읽어 상품 검색 인덱스를 거의 실시간으로 갱신한다. 소비자가 멈추면 슬롯이 WAL을 붙잡아 디스크가 차므로 지연 감시를 건다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WAL 논리 디코딩 | 행 단위 변경 이벤트를 읽는 기능 |
| 물리 복제 | 블록 수준으로 통째 복사(내용 해석 없음) |
| [REPLICA IDENTITY FULL](#replica-identity-full) | 삭제·수정 이벤트에 이전 행을 얼마나 담을지 |
| [변경 데이터 캡처](#change-data-capture-sync) | 이 기능을 이용한 동기화 방식 |

## 더 읽을거리
- [Logical Decoding (PostgreSQL 문서)](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html) — 슬롯·플러그인·주의점(직접 읽음).
- [Logical Decoding Examples (PostgreSQL 문서)](https://www.postgresql.org/docs/current/logicaldecoding-example.html) — `test_decoding` 예제(직접 읽음).
