# 자동 커밋

> 별도로 `BEGIN`하지 않으면 SQL 문장 하나하나가 그 자체로 하나의 트랜잭션이 되어 즉시 커밋되는 동작(모드). 문장 사이에 묶음이 없으므로 여러 문장으로 이루어진 작업은 중간에 끊기면 일부만 반영될 수 있다.

## 쉽게 말하면
편의점 계산대에서 물건을 하나 찍을 때마다 바로 결제가 끝나는 것과 같다. 세 물건을 한 번에 결제(하나로 묶기)하려면 "여기서부터 한 번에 계산"이라고 명시해야 한다. 안 그러면 한 개 계산하고 지갑을 잃어버려도 앞의 결제는 이미 끝나 있다.

## 자세히
(출처: PostgreSQL 튜토리얼 "Transactions", Python `sqlite3` 문서(Transaction control)를 열어 확인, 아래 재현은 이 세션에서 Python 3.13.18로 직접 실행, 2026-12-04.)
- **PostgreSQL(문서)**: 모든 문장이 트랜잭션으로 취급된다. 명시적 `BEGIN`이 없으면 각 문장에 암묵적 `BEGIN`·`COMMIT`이 붙는다. 일부 클라이언트 라이브러리는 이 명령을 자동으로 보내기도 한다.
- **Python `sqlite3`(3.12+, 문서)**: `Connection.autocommit`이 세 값을 갖는다 — `False`: 항상 트랜잭션이 열려 있고 `commit()`·`rollback()`으로 닫는다(**권장값**); `True`: SQLite 자동 커밋 모드로 `commit()`·`rollback()`이 아무 효과가 없다; `LEGACY_TRANSACTION_CONTROL`: 3.12 이전 동작이며 `isolation_level`이 제어하고 **현재 기본값**이지만 문서는 기본값이 향후 `False`로 바뀔 것이라고 한다. 레거시에서는 `INSERT/UPDATE/DELETE/REPLACE` 전에 트랜잭션을 암묵적으로 연다.
- **`close()`의 차이(문서)**: `False`면 보류 중인 트랜잭션을 롤백, `True`나 레거시에서는 암묵적 트랜잭션 제어가 없으므로 먼저 `commit()`을 호출해야 한다.
- **직접 재현(Python 3.13.18, 문장 2개 INSERT 후 `rollback()`)**: `autocommit=True` → 행 2개 남음(롤백이 효과 없음), `autocommit=False` → 행 0개(롤백됨).
- **위험(제안)**: 자동 커밋에서 "출금 → 입금"처럼 두 문장으로 쪼갠 작업은 두 문장 사이에서 실패하면 돈이 사라진다([ACID](#acid), [AI 코드의 쪼개진 쓰기 버그](#ai-split-writes-bug)). 서로 함께 성공·실패해야 하는 문장은 명시적 트랜잭션으로 묶는다.
- **언제 괜찮나**: 독립된 단일 문장(한 행 삽입 등)은 자동 커밋이 단순하고 안전하다. 긴 트랜잭션을 피하고 싶은 읽기 위주 코드에도 어울린다.
- **AI 시사점**: 드라이버·ORM의 기본 모드를 AI가 알지 못한 채 코드를 쓰면 "커밋한 줄 알았는데 안 됨/롤백한 줄 알았는데 이미 반영됨"이 생긴다. 프로젝트 지침에 연결 모드와 트랜잭션 경계를 명시한다([검증 가능한 지침 문장](#verifiable-instructions)).

## 그림으로 보기
```mermaid
flowchart TD
  S["문장 1: UPDATE ... -100"] --> C1["즉시 커밋"]
  X["💥 장애"] --> N["문장 2는 실행되지 않음"]
  C1 -.-> L["결과: 한쪽만 반영"]
```
```mermaid
flowchart LR
  A["autocommit=True: 문장마다 커밋 · rollback 무효"] --- B["autocommit=False: 항상 트랜잭션 · commit/rollback으로 경계"]
```

## 예시
```python
con = sqlite3.connect("app.db", autocommit=False)   # 3.12+ 권장 설정
cur = con.cursor()
cur.execute("UPDATE acct SET bal = bal - 60 WHERE name='alice'")
cur.execute("UPDATE acct SET bal = bal + 60 WHERE name='bob'")
con.commit()      # 둘을 함께 확정. 오류가 나면 con.rollback()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자동 커밋 | 문장마다 별도 트랜잭션 |
| 명시적 트랜잭션 | BEGIN~COMMIT로 여러 문장을 묶음 |
| [ACID](#acid) | 묶인 트랜잭션이 지키는 성질 |
| [세이브포인트](#savepoint) | 열린 트랜잭션 안에서만 의미 있음 |

## 더 읽을거리
- [Transactions (PostgreSQL Tutorial)](https://www.postgresql.org/docs/current/tutorial-transactions.html) — 문장마다 암묵적 BEGIN·COMMIT(열어서 확인).
- [sqlite3 — Transaction control (Python Docs)](https://docs.python.org/3/library/sqlite3.html#transaction-control) — autocommit 속성 세 값(열어서 확인).
