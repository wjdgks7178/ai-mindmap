# CREATE INDEX CONCURRENTLY

> PostgreSQL에서 테이블에 쓰기(INSERT·UPDATE·DELETE)를 막지 않고 인덱스를 만드는 옵션. 운영 중인 큰 테이블에 인덱스를 추가할 때 서비스 중단을 피하기 위해 쓴다. 대신 더 오래 걸리고 제약이 있다.

## 쉽게 말하면
영업 중인 식당 주방에 새 선반을 설치하는 일이다. 일반 설치(그냥 CREATE INDEX)는 주방을 닫고 하고, CONCURRENTLY는 영업을 하면서 요리사 동선을 피해 천천히 설치한다. 시간은 더 걸리지만 손님은 계속 받는다.

## 자세히
(출처: PostgreSQL 공식 문서 `CREATE INDEX`를 열어 확인, 2026-12-04. 버전별 차이는 문서를 확인.)
- **일반 빌드**: 끝날 때까지 INSERT·UPDATE·DELETE를 잠그고 읽기는 허용한다. **CONCURRENTLY**는 그 쓰기 잠금을 피하는 대신 **더 많은 작업과 더 긴 시간**이 든다.
- **동작(문서)**: ① 한 트랜잭션에서 카탈로그에 "invalid" 인덱스로 등록 ② **테이블 스캔을 두 번**(각각 별도 트랜잭션) 수행 ③ 각 스캔 전에 테이블을 수정한 기존 트랜잭션이 끝나길 기다림 ④ 두 번째 스캔 뒤, 그 이전 스냅샷을 가진 트랜잭션이 끝날 때까지 기다림. 이 기다림이 끝나기 전에는 인덱스를 쓸 수 없다.
- **제약(문서)**
  - **트랜잭션 블록 안에서 실행 불가**
  - 테이블당 **동시 빌드는 하나**만, 빌드 중 테이블 스키마 변경 불가
  - **파티션 테이블 미지원** — 파티션마다 CONCURRENTLY로 만든 뒤 파티션 인덱스를 일반으로 생성
  - 임시 테이블은 항상 일반 빌드
- **실패 시**: 교착 상태나 유일성 위반 등으로 실패하면 **INVALID 인덱스**가 남는다. 쿼리는 무시하지만 갱신 오버헤드는 계속 든다(`\d`에서 INVALID로 표시). 권장 조치는 **삭제 후 재시도**. 대안으로 `REINDEX INDEX CONCURRENTLY`가 언급된다(세부는 REINDEX 문서).
- **유일 인덱스**: 빌드 중에도 다른 트랜잭션에 대해 유일성 제약이 적용되어, 인덱스를 쓸 수 있게 되기 전이나 빌드가 실패해도 위반이 다른 쿼리에서 나타날 수 있다. 실패한 invalid 유일 인덱스도 유일성을 계속 강제한다.
- **마이그레이션 팁(제안)**: 마이그레이션 도구가 기본으로 트랜잭션으로 감싸면 CONCURRENTLY가 실패하므로 해당 마이그레이션만 트랜잭션을 끄도록 설정한다. 완료 후 INVALID 인덱스가 남았는지 확인한다.
- **AI 시사점**: AI가 만든 마이그레이션은 큰 테이블에 일반 `CREATE INDEX`를 쓰는 경우가 많다. 규칙에 "운영 DB의 큰 테이블 인덱스는 CONCURRENTLY"를 넣고 훅이나 리뷰로 확인한다([DB 마이그레이션과 롤백 호환](#db-migration-rollback-compat)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 세션
  participant T as 테이블
  S->>T: invalid 인덱스 등록
  S->>T: 1차 스캔 (기존 쓰기 트랜잭션 대기)
  S->>T: 2차 스캔 (이전 스냅샷 대기)
  S->>T: 인덱스 유효화 → 사용 가능
```
```mermaid
flowchart LR
  N["일반 CREATE INDEX: 쓰기 잠금 · 빠름"] --- C["CONCURRENTLY: 쓰기 허용 · 느림 · 제약 있음"]
```

## 예시
```sql
-- 트랜잭션 밖에서 실행
CREATE INDEX CONCURRENTLY idx_orders_customer ON orders (customer_id);
-- 실패해 INVALID가 남았다면
DROP INDEX CONCURRENTLY idx_orders_customer;
CREATE INDEX CONCURRENTLY idx_orders_customer ON orders (customer_id);
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CONCURRENTLY | 쓰기 허용, 느림, 실패 시 INVALID 가능 |
| 일반 CREATE INDEX | 쓰기를 막고 빠름 |
| [인덱스의 쓰기 비용](#index-write-overhead) | 만든 뒤 쓰기 오버헤드 |
| [B-tree 인덱스](#btree-index) | 만드는 인덱스의 기본 구조 |

## 더 읽을거리
- [CREATE INDEX (PostgreSQL Docs)](https://www.postgresql.org/docs/current/sql-createindex.html) — CONCURRENTLY 동작과 주의(열어서 확인).
