# 세이브포인트

> 트랜잭션 안에 표시를 남겨 두고, 문제가 생기면 그 지점까지만 되돌리는(`ROLLBACK TO`) 기능. 트랜잭션 전체를 취소하지 않고 일부 단계만 버리고 이어 갈 수 있다.

## 쉽게 말하면
게임에서 중간 저장 지점을 만들어 두는 것과 같다. 이후 단계에서 실수하면 처음부터 다시 하지 않고 저장 지점으로 돌아가 다른 선택을 한다. 저장 지점 이전에 한 일은 그대로 유지된다.

## 자세히
(출처: PostgreSQL 공식 튜토리얼 "Transactions"를 열어 확인, 아래 재현은 이 세션에서 SQLite 3.53.1로 직접 실행, 2026-12-04.)
- **정의(문서)**: 세이브포인트는 트랜잭션의 **일부를 버리고 나머지는 유지**하게 해 준다.
- **문서 예시**: Alice에서 100달러를 빼고 → `SAVEPOINT my_savepoint` → Bob에게 100달러 더함 → "아차, Bob이 아니라 Wally" → `ROLLBACK TO my_savepoint` → Wally에게 100달러 더함 → `COMMIT`. 세이브포인트 **이전의 변경은 유지**되고 이후의 변경은 폐기된다.
- **반복 사용**: 롤백 후에도 세이브포인트는 정의된 채로 남아 **여러 번 되돌아갈 수 있다**(문서).
- **오류 상태 복구**: 트랜잭션 블록에서 오류가 나면 PostgreSQL은 블록을 중단(aborted) 상태로 만들어 `COMMIT`·`ROLLBACK`을 제외한 명령을 거부한다. 문서는 `ROLLBACK TO`가 전체를 롤백하고 다시 시작하는 것 말고 이런 중단 블록의 제어를 되찾는 **유일한 방법**이라고 한다. 그래서 "일부 문장 실패를 허용하고 계속" 패턴에 쓰인다(예: 실패 가능한 삽입 전에 세이브포인트).
- **직접 재현(SQLite, 같은 시나리오)**: `alice 100, bob 0, wally 0`에서 위 순서를 실행하니 최종 `alice 0, bob 0, wally 100`. Bob에게 더한 변경만 되돌려지고 Alice에서 뺀 변경은 유지되었다.
- **쓸 때 주의(제안)**: 세이브포인트가 많으면 관리가 복잡해지고 ORM·프레임워크가 내부적으로 쓰기도 한다. 남발하지 말고 "실패해도 계속할 구간"에만 건다. 트랜잭션이 길수록 [격리 수준](#isolation-levels)·잠금 보유 시간이 늘어난다.
- **AI 시사점**: AI가 쓴 배치 처리 코드가 한 행 오류로 전체 트랜잭션을 날리거나, 반대로 오류를 삼키고 중단 상태에서 계속 실행하다 실패하는 경우가 있다. 구간별 세이브포인트와 명시적 오류 처리를 요구한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant T as 트랜잭션
  T->>T: Alice -100
  T->>T: SAVEPOINT sp
  T->>T: Bob +100
  T->>T: ROLLBACK TO sp (Bob 변경 취소)
  T->>T: Wally +100
  T->>T: COMMIT (Alice -100, Wally +100 반영)
```
```mermaid
flowchart LR
  B["BEGIN"] --> S1["단계 1 유지"] --> SP["SAVEPOINT"] --> S2["단계 2"] -->|"실패"| RT["ROLLBACK TO: 단계 2만 취소"] --> S3["단계 3"] --> C["COMMIT"]
```

## 예시
```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE name = 'Alice';
SAVEPOINT my_savepoint;
UPDATE accounts SET balance = balance + 100 WHERE name = 'Bob';
ROLLBACK TO my_savepoint;     -- Bob 변경만 취소
UPDATE accounts SET balance = balance + 100 WHERE name = 'Wally';
COMMIT;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 세이브포인트 | 트랜잭션 일부만 되돌림 |
| ROLLBACK | 트랜잭션 전체 취소 |
| [ACID](#acid) | 트랜잭션 전체의 보장 |
| [자동 커밋](#autocommit) | 세이브포인트를 쓸 트랜잭션 자체가 없는 모드 |

## 더 읽을거리
- [Transactions (PostgreSQL Tutorial)](https://www.postgresql.org/docs/current/tutorial-transactions.html) — SAVEPOINT·ROLLBACK TO, 중단 상태(열어서 확인).
