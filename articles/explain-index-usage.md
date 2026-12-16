# EXPLAIN으로 인덱스 사용 확인

> 벡터 검색 SQL 앞에 `EXPLAIN (ANALYZE, BUFFERS)`를 붙여 **인덱스를 실제로 타는지, 시간이 어디서 쓰이는지** 확인하는 방법.

## 쉽게 말하면
내비게이션이 고속도로(인덱스)를 탔는지 일반 국도(전체 훑기)를 탔는지 경로 기록을 열어 보는 것이다. 느리다면 경로부터 본다.

## 자세히
(pgvector README, 2026-12-16 확인.)
- 실행: `EXPLAIN (ANALYZE, BUFFERS) SELECT ... ORDER BY embedding <=> $1 LIMIT 5;` 계획에 인덱스 스캔이 나오는지 본다.
- 인덱스를 안 타면 README 권고 순서: ① **쿼리 모양** 점검 — 거리 연산자로 `ORDER BY`, `LIMIT` 있음, 오름차순, ② 인덱스의 [연산자 클래스](#operator-class-matching)가 쿼리 연산자와 일치, ③ 트랜잭션 안에서 `SET LOCAL enable_seqscan = off;`로 인덱스 강제 시험.
- 주의: 작은 테이블은 전체 스캔이 더 빠를 수 있어 플래너가 인덱스를 안 쓰는 게 정상일 수 있다.
- 시험용 설정은 진단용이며 운영 설정으로 남기지 않는다(권고).

## 그림으로 보기
```mermaid
flowchart TD
  Q["느린 벡터 쿼리"] --> E["EXPLAIN ANALYZE BUFFERS"]
  E --> I{"인덱스 스캔?"}
  I -->|"예"| T["probes·재현율 조정"]
  I -->|"아니오"| S["쿼리 모양·연산자 클래스 점검"]
  S --> F["SET LOCAL enable_seqscan=off 시험"]
```

## 예시
```sql
BEGIN;
SET LOCAL enable_seqscan = off;
EXPLAIN (ANALYZE, BUFFERS) SELECT id FROM items ORDER BY embedding <-> '[1,2,3]' LIMIT 5;
ROLLBACK;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| EXPLAIN | 계획만 |
| EXPLAIN ANALYZE | 실제 실행 시간 포함 |
| BUFFERS | 읽은 페이지 수 |

## 더 읽을거리
- [pgvector README](https://github.com/pgvector/pgvector) — EXPLAIN 디버깅 절차.
