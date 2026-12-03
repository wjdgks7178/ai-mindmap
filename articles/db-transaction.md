# 트랜잭션

> 여러 SQL 문을 **전부 성공하거나 전부 취소되는 하나의 작업 단위**로 묶는 기능이다. 계좌 이체처럼 "A에서 빼고 B에 넣는" 중간에 오류가 나도 돈이 사라지지 않게 한다.

## 쉽게 말하면
은행 이체를 "출금 후 입금" 두 동작으로 하다가 중간에 정전되면 돈이 증발한다. 트랜잭션은 두 동작을 **한 봉투**에 넣어 봉투째 처리한다. 봉투가 열리지 못하면 처음 상태로 돌아간다.

## 자세히
(출처: PostgreSQL 공식 튜토리얼 "Transactions"를 열어 확인, 2026-12-03. 다른 DB는 세부가 다를 수 있다.)
- **세 가지 보장**: **원자성(atomicity)** 전부 아니면 전무, **지속성(durability)** `COMMIT`이 반환되면 충돌이 나도 영구 저장소에 기록됨, **격리(isolation)** 다른 트랜잭션은 커밋 후에야 변경을 보며 그때도 한꺼번에 본다.
- **명령**: `BEGIN`(시작), `COMMIT`(영구 반영), `ROLLBACK`(BEGIN 이후 모든 변경 취소). 이체 도중 잔액이 음수가 된 걸 발견하면 `COMMIT` 대신 `ROLLBACK`.
- **자동 커밋**: PostgreSQL은 모든 문장을 트랜잭션 안에서 실행한다. 명시적 `BEGIN`이 없으면 각 문장이 암묵적으로 BEGIN/COMMIT으로 감싸지고, 실패한 문장은 알아서 롤백된다. 일부 클라이언트 라이브러리는 BEGIN·COMMIT을 자동으로 호출하므로 사용하는 인터페이스 문서를 확인한다.
- **오류와 중단 상태**: 블록 안에서 오류가 나면 트랜잭션은 끝나지 않고 **aborted 상태**가 되어 `COMMIT`·`ROLLBACK` 외의 명령을 모두 거부한다(이때 COMMIT은 ROLLBACK처럼 동작).
- **세이브포인트**: 일부만 되돌린다. `SAVEPOINT my_savepoint;` … `ROLLBACK TO my_savepoint;` — 그 이후 변경만 취소, 이전은 유지. `RELEASE SAVEPOINT`로 해제. aborted 상태에서 전체를 롤백하지 않고 복구하는 유일한 방법이 `ROLLBACK TO`.
- **AI·앱 개발 맥락(일반론)**: 주문 생성+재고 차감+결제 기록처럼 **함께 성공해야 하는 쓰기**는 하나의 트랜잭션으로 묶는다. AI가 만든 코드가 각 단계를 별도 호출로 쪼개 두면 중간 실패 시 데이터가 어긋난다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 앱
  participant DB
  앱->>DB: BEGIN
  앱->>DB: Alice 잔액 -100
  앱->>DB: Bob 잔액 +100
  alt 모두 성공
    앱->>DB: COMMIT
  else 오류
    앱->>DB: ROLLBACK
  end
```
```mermaid
flowchart LR
  T["트랜잭션"] --> A["원자성"]
  T --> D["지속성"]
  T --> I["격리"]
```

## 예시
```sql
BEGIN;
UPDATE accounts SET balance = balance - 100.00 WHERE name = 'Alice';
UPDATE accounts SET balance = balance + 100.00 WHERE name = 'Bob';
COMMIT;
```
교육 활동: 중간에 `ROLLBACK`을 넣어 어느 변경도 반영되지 않음을 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 트랜잭션 | 여러 문장을 한 묶음으로 처리 |
| 자동 커밋 | 문장마다 개별 트랜잭션 |
| 세이브포인트 | 트랜잭션 내부의 부분 취소 지점 |
| [인덱스](#db-index) | 조회 속도 최적화(무결성이 아님) |
| [DB 백업](#db-backup) | 커밋 이후의 재해 복구 수단 |

## 더 읽을거리
- [PostgreSQL — Transactions tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html) — 이체 예제·BEGIN/COMMIT/ROLLBACK·세이브포인트(열어서 확인).
