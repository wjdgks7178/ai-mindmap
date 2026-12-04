# AI 코드의 쪼개진 쓰기 버그

> 함께 성공하거나 함께 실패해야 하는 여러 데이터베이스 쓰기를 트랜잭션으로 묶지 않고 따로 실행해, 중간 장애나 동시 요청 때 데이터가 어긋나는 버그. AI가 쓴 "잘 돌아가는 것처럼 보이는" 코드에서 자주 보이는 유형이다.

## 쉽게 말하면
계좌 이체를 "출금 전표 한 장, 입금 전표 한 장"으로 따로 처리하는 직원과 같다. 두 전표 사이에 일이 터지면 돈이 사라지고, 두 직원이 같은 잔액을 보고 동시에 출금하면 한 번만 차감된 것처럼 장부가 틀어진다. 평소 한 명씩 천천히 테스트할 때는 이런 문제가 안 보인다.

## 자세히
(출처: PostgreSQL 공식 문서(Transactions, Transaction Isolation), Python `sqlite3` 문서를 열어 확인, 아래 재현은 이 세션에서 SQLite로 직접 실행, 2026-12-04. "AI가 자주 만든다"는 관찰은 일반적 경험담이며 이번에 통계로 확인한 것이 아니다.)
- **유형 1: 쪼개진 쓰기(중간 장애)**: 트랜잭션 없이 `UPDATE`(출금)를 실행한 뒤 `UPDATE`(입금) 전에 오류·크래시가 나면 앞의 쓰기는 이미 커밋되어 있다. **재현**: `alice 100, bob 0`에서 alice −60 실행 후 중간 장애로 입금을 못 하면 `alice 40, bob 0`, 합계 40(60이 사라짐). 이는 [자동 커밋](#autocommit)에서 문장마다 커밋되기 때문이다.
- **유형 2: 읽고-계산하고-쓰기 경쟁(lost update)**: 앱이 `SELECT`로 잔액을 읽고 계산한 뒤 `UPDATE ... SET bal=?`로 덮어쓰면 동시 요청이 같은 값을 읽어 한쪽 변경이 사라진다. **재현(SQLite, 스레드 2개가 100에서 각각 30 출금)**: 결과 `70`(정상은 `40`). 같은 일을 `UPDATE acct SET bal = bal - 30 WHERE id=1 AND bal >= 30`처럼 **한 문장으로** 하면 `40`.
- **원인**: 개별 문장은 맞게 보이고 단일 사용자 테스트는 통과하므로 리뷰·테스트에서 놓치기 쉽다. 동시성과 실패 지점은 코드에 보이지 않는다.
- **방어 1: 트랜잭션으로 묶기**: 함께 성공해야 하는 쓰기는 `BEGIN … COMMIT`으로 묶고 오류 시 `ROLLBACK`([ACID](#acid)).
- **방어 2: 상대 갱신·조건부 갱신**: `bal = bal - n WHERE bal >= n`처럼 DB가 원자적으로 처리하게 한다(위 재현). 
- **방어 3: 격리 수준·재시도**: 높은 격리(Repeatable Read·Serializable)를 쓰면 DB가 충돌을 직렬화 오류로 알려 주고 앱이 **재시도**해야 한다([격리 수준](#isolation-levels)). 잠금(`SELECT … FOR UPDATE`)은 일반 DB 지식으로, 이번에 문서로 확인하지 않았다.
- **방어 4: 테스트**: 동시 요청·중간 실패 주입 테스트를 요구한다. AI에게 "이 작업이 중간에 실패하거나 동시에 두 번 실행되면 어떻게 되나?"를 체크 항목으로 묻는다([검증 가능한 지침 문장](#verifiable-instructions)).
- **외부 호출이 섞이면**: 결제 API 호출과 DB 쓰기를 한 트랜잭션으로 묶을 수 없으므로 멱등 키·보상 처리가 필요하다(일반 지식).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 요청 A
  participant B as 요청 B
  participant D as DB
  A->>D: SELECT bal (100)
  B->>D: SELECT bal (100)
  A->>D: UPDATE bal=70
  B->>D: UPDATE bal=70
  Note over D: 두 번 출금했는데 70 (정상 40)
```
```mermaid
flowchart LR
  X["쪼개진 쓰기"] --> F1["중간 장애 → 일부만 반영"]
  X --> F2["동시 실행 → lost update"]
  Y["트랜잭션 + 원자적 UPDATE + 재시도"] --> OK["일관된 결과"]
```

## 예시
```python
# 위험: 읽고 계산해 덮어쓰기
bal = db.execute("SELECT bal FROM acct WHERE id=1").fetchone()[0]
db.execute("UPDATE acct SET bal=? WHERE id=1", (bal - 30,))

# 안전: 한 문장으로 원자적 갱신
db.execute("UPDATE acct SET bal = bal - 30 WHERE id=1 AND bal >= 30")
```
이체는 `BEGIN` 안에서 출금·입금을 함께 실행하고 `COMMIT`한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 쪼개진 쓰기 | 묶여야 할 쓰기가 따로 커밋됨 |
| lost update | 동시 읽고-덮어쓰기로 갱신이 사라짐 |
| [ACID](#acid) | 이를 막는 트랜잭션 보장 |
| [격리 수준](#isolation-levels) | 동시성 충돌 처리 강도 |

## 더 읽을거리
- [Transactions (PostgreSQL Tutorial)](https://www.postgresql.org/docs/current/tutorial-transactions.html) — 원자성 설명(열어서 확인).
- [Transaction Isolation (PostgreSQL Docs)](https://www.postgresql.org/docs/current/transaction-iso.html) — 이상 현상과 재시도(열어서 확인).
