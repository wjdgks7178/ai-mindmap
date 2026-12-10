# 병렬 인덱스 빌드

> pgvector의 HNSW·IVFFlat 빌드는 `max_parallel_maintenance_workers`(기본 2 + 리더)로 병렬화하며, HNSW는 `maintenance_work_mem`이 그래프를 담을 만큼 커야 빠르다.

## 쉽게 말하면
큰 도서관 색인 작업을 여러 사서가 나눠 하되, 작업대(메모리)가 충분히 커야 한다.

## 자세히
(pgvector README 직접 확인.)
```sql
SET maintenance_work_mem = '8GB';
SET max_parallel_maintenance_workers = 7;
```
- 기본 `max_parallel_maintenance_workers`는 2(리더 별도). 더 많은 워커를 쓰려면 `max_parallel_workers`(기본 8)도 올려야 할 수 있다.
- 진행 상황: `pg_stat_progress_create_index`.
- HNSW 빌드 속도: 그래프가 `maintenance_work_mem`에 들어가야 빠르다. 메모리가 부족하면 느려진다(문서의 취지).
- 서버 전체 메모리를 넘기지 않도록 값을 조정한다(일반 주의).

## 그림으로 보기
```mermaid
flowchart LR
  M["maintenance_work_mem 크게"] --> B["HNSW 그래프 메모리 적재"]
  W["max_parallel_maintenance_workers"] --> P["병렬 빌드"]
```

## 예시
대량 임베딩 재색인 시 일시적으로 메모리·워커를 올려 빌드 시간을 단축.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 메모리 | 그래프를 담는 공간 |
| 워커 | 병렬 처리 수 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
