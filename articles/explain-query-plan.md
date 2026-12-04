# EXPLAIN 쿼리 계획

> 데이터베이스가 쿼리를 어떻게 실행할지 계획(전체 스캔인지 인덱스 사용인지, 예상 비용·행 수)을 미리 보여 주는 명령. 인덱스를 만들었는데 실제로 쓰이는지, 쿼리가 왜 느린지 확인하는 첫 도구다.

## 쉽게 말하면
내비게이션이 출발 전에 경로를 미리 보여 주는 것이다. "서울-부산을 모든 골목 훑으며 간다(전체 스캔)"인지 "고속도로로 간다(인덱스)"인지 보고, 느릴 만한 경로면 길(인덱스)을 새로 내거나 질문을 바꾼다.

## 자세히
(출처: PostgreSQL 공식 문서 "Using EXPLAIN"을 열어 확인, 아래 SQLite 결과는 이 세션에서 직접 실행, 2026-12-04. 출력 형식은 DB·버전마다 다르다.)
- **EXPLAIN vs EXPLAIN ANALYZE(PostgreSQL)**: `EXPLAIN`은 실행하지 않고 계획과 **예상** 비용만 보여 준다. `EXPLAIN ANALYZE`는 쿼리를 **실제로 실행**해 실제 소요 시간과 행 수를 덧붙인다.
- **스캔 종류(PostgreSQL)**: **Seq Scan**은 테이블의 모든 행을 읽는다(작은 테이블이나 대부분의 행이 조건에 맞을 때 최선일 수 있음). **Index Scan**은 인덱스 순서로 행을 가져와 `WHERE unique1 = 42` 같은 단일 행 조회에 좋다. **Bitmap Heap Scan**은 인덱스로 위치를 찾아 물리 순서로 정렬한 뒤 읽으며 중간 정도 선택도에 맞는다.
- **비용 읽기**: `(cost=0.00..445.00 rows=10000 width=244)` = 첫 행 전까지의 시작 비용, 끝까지의 총 비용, 예상 행 수, 평균 행 폭(바이트). 비용은 임의 단위(`seq_page_cost = 1.0` 기준)이고 부모 노드 비용은 자식 비용을 포함한다.
- **주의(문서)**: `EXPLAIN ANALYZE`는 `INSERT`·`UPDATE`·`DELETE`·`MERGE`도 **실제로 데이터를 바꾼다**. 안전하게 분석하려면 `BEGIN; EXPLAIN ANALYZE …; ROLLBACK;`로 감싼다.
- **통계**: 행 수 예상은 `ANALYZE`가 표본으로 모은 통계에 의존해 실행마다 달라질 수 있다. 예상과 실제 행 수가 크게 다르면 통계가 낡았을 수 있으니 `ANALYZE`를 다시 돌려 본다.
- **직접 확인(SQLite 3.53.1, 5만 행)**: 인덱스 전 `SCAN orders`, `CREATE INDEX` 후 `SEARCH orders USING INDEX idx_orders_customer (customer_id=?)` — 계획이 전체 스캔에서 인덱스 검색으로 바뀐다.
- **AI 시사점(제안)**: AI가 만든 쿼리·마이그레이션에서 인덱스를 추가했다면 "EXPLAIN으로 실제 사용 여부를 확인했나"를 PR 체크 항목에 둔다. 에이전트의 DB 도구에 읽기 전용 EXPLAIN만 허용하면 안전하게 진단시킬 수 있다(ANALYZE의 부작용 주의, [dry_run 기본값](#dry-run-default)).

## 그림으로 보기
```mermaid
flowchart TD
  Q["쿼리"] --> P["플래너: 가능한 계획 비교"]
  P --> S["Seq Scan: 전체 읽기"]
  P --> I["Index Scan: 인덱스로 직접"]
  P --> B["Bitmap Heap Scan: 중간 선택도"]
  P --> X["가장 싼 계획을 선택"]
```
```mermaid
flowchart LR
  E["EXPLAIN: 실행 안 함 · 예상"] --- A["EXPLAIN ANALYZE: 실행함 · 실제 시간"]
  A --> W["쓰기 쿼리는 BEGIN … ROLLBACK 로 감싸기"]
```

## 예시
```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;
-- 인덱스 전: SCAN orders
CREATE INDEX idx_orders_customer ON orders(customer_id);
-- 인덱스 후: SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
```
```sql
-- PostgreSQL: 쓰기 쿼리를 안전하게 분석
BEGIN;
EXPLAIN ANALYZE UPDATE orders SET total = total + 1 WHERE customer_id = 42;
ROLLBACK;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| EXPLAIN | 계획과 예상 비용(실행 안 함) |
| EXPLAIN ANALYZE | 실제 실행 + 실제 시간 |
| [B-tree 인덱스](#btree-index) | 계획이 선택하는 기본 구조 |
| [인덱스의 쓰기 비용](#index-write-overhead) | 인덱스를 늘릴 때의 비용 |

## 더 읽을거리
- [Using EXPLAIN (PostgreSQL Docs)](https://www.postgresql.org/docs/current/using-explain.html) — EXPLAIN과 ANALYZE, 스캔 종류, 비용(열어서 확인).
