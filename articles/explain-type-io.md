# EXPLAIN (TYPE IO)

> 쿼리를 실행하지 않고, 그 문장이 **어떤 테이블·열·값 범위를 읽고 어디에 쓰는지**를 JSON으로 보여 주는 Trino의 EXPLAIN 옵션.

## 쉽게 말하면
공사 전에 "이 작업이 건드릴 방과 벽 목록"만 먼저 뽑아 보는 도면이다. 실제로 공사하지 않고 영향 범위를 확인한다.

## 자세히
(Trino 공식 문서 EXPLAIN 페이지를 직접 읽었다.)
- 문법: `EXPLAIN (TYPE IO, FORMAT JSON) <문장>`. 옵션 TYPE은 LOGICAL·DISTRIBUTED·VALIDATE·IO.
- 출력 JSON: `inputTableColumnInfos`(입력 테이블별 열 제약 = 값 범위와 추정치), `outputTable`, 전체 추정치.
- 쓰임: 파티션·조건이 실제로 범위를 좁혔는지, 불필요한 큰 테이블을 읽지 않는지 사전 점검.
- 참고: 문서의 예제는 쿼리와 출력 테이블명이 맞지 않는 부분이 있어, 형식 이해용으로만 보는 것이 좋다.
- 실행해서 실제 값을 보려면 [EXPLAIN ANALYZE](#explain-analyze-scan-files).

## 그림으로 보기
```mermaid
flowchart LR
  S["SQL 문장"] --> E["EXPLAIN TYPE IO"]
  E --> J["JSON: 읽을 테이블·열 범위·쓸 테이블"]
  J --> C["실행 전 영향 범위 점검"]
```

## 예시
```sql
EXPLAIN (TYPE IO, FORMAT JSON)
SELECT * FROM orders WHERE order_date >= DATE '2026-01-01';
```
출력의 열 제약에 `order_date` 범위가 잡혀 있으면 조건이 반영된 것이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TYPE IO | 접근 대상·범위(실행 안 함) |
| [TYPE DISTRIBUTED](#explain-fragment-types) | 실행 단계(조각) 구조 |
| EXPLAIN ANALYZE | 실제 실행 후 통계 |

## 더 읽을거리
- [Trino: EXPLAIN](https://trino.io/docs/current/sql/explain.html) — 직접 읽음.
