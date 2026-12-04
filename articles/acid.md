# ACID

> 데이터베이스 트랜잭션이 지켜야 하는 네 가지 성질의 머리글자: 원자성(Atomicity), 일관성(Consistency), 격리성(Isolation), 지속성(Durability). 여러 단계 작업을 "전부 되거나 전혀 안 되거나"로 만들어 데이터가 어중간한 상태로 남지 않게 한다.

## 쉽게 말하면
은행 송금은 "내 계좌에서 빼기"와 "상대 계좌에 넣기"가 한 묶음이어야 한다. 중간에 정전이 나도 돈이 사라지거나 두 배가 되면 안 된다. ACID는 이 묶음을 믿을 수 있게 만드는 네 가지 약속이다.

## 자세히
(출처: PostgreSQL 공식 문서 "Transactions" 튜토리얼과 "Transaction Isolation"을 열어 확인, 아래 재현은 이 세션에서 SQLite 3.53.1로 직접 실행, 2026-12-04. ACID라는 약어 자체의 정의는 문서가 약어로 정리하지 않아 일반 용어 정의를 따른다.)
- **A 원자성(Atomicity)**: 문서는 "다른 트랜잭션의 관점에서 완전히 일어나거나 전혀 일어나지 않는다"고 쓴다. 중간 상태는 다른 세션에 보이지 않고 실패하면 어떤 단계도 적용되지 않는다. 송금 예시(Alice → Bob 100달러)처럼 여러 갱신을 하나로 묶는다.
- **C 일관성(Consistency)**: 트랜잭션 전후에 무결성 제약(기본 키·외래 키·CHECK 등)이 지켜진다(일반 정의). 제약을 어기면 트랜잭션이 실패해 롤백된다.
- **I 격리성(Isolation)**: 커밋되지 않은 변경은 다른 트랜잭션에 보이지 않고, 완료되면 변경이 "동시에 보이게" 된다. 정도는 [격리 수준](#isolation-levels)으로 조절한다.
- **D 지속성(Durability)**: 커밋이 보고되기 전에 모든 갱신이 영구 저장소(디스크)에 기록되도록 보장하므로 커밋 직후 충돌이 나도 트랜잭션을 잃지 않는다(문서).
- **직접 재현 1(원자성+일관성)**: `alice 100, bob 0`에서 트랜잭션 안에서 alice를 150 빼면 CHECK(`bal>=0`) 위반으로 실패 → 롤백 후 `[('alice',100),('bob',0)]` 그대로.
- **직접 재현 2(트랜잭션 없이 쪼갠 쓰기)**: 트랜잭션 없이 alice에서 60을 빼는 문장 실행 후 "충돌"이 나 bob에게 더하는 문장이 실행되지 않으면 `alice 40, bob 0`, 합계 40 — 돈 60이 사라졌다([AI 코드의 쪼개진 쓰기 버그](#ai-split-writes-bug)).
- **한계**: ACID는 단일 DB 안의 트랜잭션 성질이다. 여러 서비스·외부 API에 걸친 작업은 별도의 패턴(사가, 멱등성 등)이 필요하다. 모든 NoSQL이 ACID를 제공하는 것은 아니다(일반 지식).

## 그림으로 보기
```mermaid
flowchart TD
  T["트랜잭션 BEGIN"] --> S1["단계 1: 출금"] --> S2["단계 2: 입금"] --> Q{"모두 성공?"}
  Q -->|"예"| C["COMMIT: 영구 기록(D), 동시에 보임(I)"]
  Q -->|"아니오"| R["ROLLBACK: 아무것도 적용 안 됨(A)"]
```
```mermaid
flowchart LR
  A["A 원자성: 전부 또는 전무"] --- C["C 일관성: 제약 유지"] --- I["I 격리성: 중간 상태 비가시"] --- D["D 지속성: 커밋 후 보존"]
```

## 예시
```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE name = 'alice';
UPDATE accounts SET balance = balance + 100 WHERE name = 'bob';
COMMIT;   -- 둘 다 반영. 실패하면 ROLLBACK 되어 둘 다 취소
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ACID | 단일 DB 트랜잭션의 네 성질 |
| [격리 수준](#isolation-levels) | I를 얼마나 엄격히 할지 |
| [세이브포인트](#savepoint) | 트랜잭션 안에서 일부만 되돌림 |
| [자동 커밋](#autocommit) | 문장마다 따로 커밋하는 모드 |

## 더 읽을거리
- [Transactions (PostgreSQL Tutorial)](https://www.postgresql.org/docs/current/tutorial-transactions.html) — 원자성·지속성·격리 설명, 송금 예(열어서 확인).
- [Transaction Isolation (PostgreSQL Docs)](https://www.postgresql.org/docs/current/transaction-iso.html) — 격리 수준(열어서 확인).
