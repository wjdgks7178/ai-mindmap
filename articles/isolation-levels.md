# 격리 수준

> 동시에 실행되는 트랜잭션이 서로의 변경을 얼마나 볼 수 있는지 정하는 수준. SQL 표준은 네 단계(Read uncommitted, Read committed, Repeatable read, Serializable)를 정의하고 높을수록 이상 현상이 줄어드는 대신 충돌·재시도 비용이 늘어난다.

## 쉽게 말하면
여럿이 같은 공유 문서를 동시에 고칠 때 "남의 임시 작성분을 볼 수 있나?", "내가 읽는 도중 남이 고친 내용이 보여도 되나?"를 정하는 규칙이다. 규칙이 엄격할수록 결과는 일관되지만 기다리거나 다시 시도해야 하는 일이 늘어난다.

## 자세히
(출처: PostgreSQL 공식 문서 "Transaction Isolation"을 열어 확인, 2026-12-04. DB마다 구현이 다르다 — 아래는 PostgreSQL 기준.)
- **네 가지 이상 현상(문서)**
  - **Dirty read**: 커밋되지 않은 트랜잭션이 쓴 데이터를 읽음
  - **Nonrepeatable read**: 같은 행을 다시 읽었더니 첫 읽기 이후 커밋된 다른 트랜잭션이 바꿔 놓음
  - **Phantom read**: 같은 조건 쿼리를 다시 실행했더니 최근 커밋으로 일치 행 집합이 달라짐
  - **Serialization anomaly**: 커밋된 트랜잭션 묶음의 결과가 어떤 순차 실행 순서와도 맞지 않음
- **표준 표(PostgreSQL 문서)**: Read uncommitted는 dirty read가 표준상 허용되나 **PG에서는 발생 안 함**. Read committed는 dirty read 불가, 나머지 가능. Repeatable read는 dirty·nonrepeatable 불가, phantom은 표준상 허용되나 **PG에서는 불가**, serialization anomaly는 가능. Serializable은 넷 모두 불가.
- **PostgreSQL 핵심**
  - **기본값은 Read Committed**: 각 문장은 그 문장이 시작되기 전에 커밋된 데이터의 스냅샷을 본다.
  - **Read Uncommitted**를 요청할 수 있으나 PG는 Read Committed로 취급한다(MVCC 구조에 대응하는 "유일하게 합리적인 방법"이라고 문서가 설명).
  - **Repeatable Read**: 스냅샷이 트랜잭션의 첫 비트랜잭션 제어 문장 시작 시점에 찍혀 phantom read도 막는다. 동시에 커밋된 변경이 있는 행을 갱신하면 `could not serialize access due to concurrent update` 오류.
  - **Serializable**: Repeatable Read처럼 동작하되 이상을 일으킬 수 있는 의존성을 탐지(막지 않는 서술 잠금 사용). 충돌 시 SQLSTATE `40001` 직렬화 실패.
- **재시도 의무(문서)**: Repeatable Read·Serializable을 쓰는 애플리케이션은 직렬화 오류로 실패한 트랜잭션을 **다시 시도**해야 한다. 읽기 전용 트랜잭션은 이런 충돌이 없다.
- **고르는 법(제안)**: 대부분 Read Committed로 충분하고, 같은 트랜잭션 안에서 일관된 읽기가 필요하면 Repeatable Read, 정합성이 최우선이고 재시도를 구현할 수 있으면 Serializable. 높은 격리는 [ACID](#acid)의 I를 강화하는 선택이다.
- **AI 시사점**: AI가 만든 코드는 격리 수준과 재시도를 고려하지 않고 "읽고 계산해 쓰기"(잔액 확인 후 차감)를 쓰는 경우가 많다. 동시성 시나리오 테스트를 요구한다([AI 코드의 쪼개진 쓰기 버그](#ai-split-writes-bug)).

## 그림으로 보기
```mermaid
flowchart TD
  RU["Read uncommitted (PG: Read committed와 동일)"] --> RC["Read committed (PG 기본)"]
  RC --> RR["Repeatable read: 트랜잭션 단위 스냅샷"]
  RR --> SZ["Serializable: 직렬화 이상까지 차단, 재시도 필요"]
```
```mermaid
sequenceDiagram
  participant A as 트랜잭션 A
  participant B as 트랜잭션 B
  A->>A: 행 읽기 (값 10)
  B->>B: 같은 행 20으로 수정 후 커밋
  A->>A: 다시 읽기
  Note over A: Read committed: 20 (nonrepeatable) / Repeatable read: 10
```

## 예시
```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT balance FROM accounts WHERE id = 1;
-- 다른 세션이 id=1을 바꿔 커밋해도 이 트랜잭션에서는 같은 값
UPDATE accounts SET balance = balance - 100 WHERE id = 1;  -- 충돌 시 40001 오류 → 재시도
COMMIT;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 격리 수준 | 동시 트랜잭션 간 가시성 규칙 |
| [ACID](#acid) | 트랜잭션 보장 네 가지 중 I(격리) |
| [세이브포인트](#savepoint) | 트랜잭션 일부만 되돌림 |
| [자동 커밋](#autocommit) | 문장마다 트랜잭션이 되는 모드 |

## 더 읽을거리
- [Transaction Isolation (PostgreSQL Docs)](https://www.postgresql.org/docs/current/transaction-iso.html) — 이상 현상 표, PG의 동작, 재시도(열어서 확인).
