# lists와 probes 튜닝

> IVFFlat은 **lists(군집 수)** 와 **probes(검색할 군집 수)** 로 속도와 재현율을 조절한다. lists는 `rows/1000`(100만 행까지), probes 기본은 `sqrt(lists)`.

## 쉽게 말하면
도서관을 구역(list)으로 나누고, 검색할 때 몇 개 구역(probes)을 뒤져 볼지 정하는 것이다. 많이 뒤질수록 정확하고 느리다.

## 자세히
(pgvector README 직접 확인.)
- **lists 권장**: 100만 행까지는 `rows / 1000`, 그 이상은 `sqrt(rows)`.
- **probes**: 기본값 `-1`은 `sqrt(lists)`를 뜻한다. 이 값에서 시작해 재현율을 올리려면 키운다.
```sql
CREATE INDEX ON items USING ivfflat (embedding vector_l2_ops) WITH (lists = 100);
SET ivfflat.probes = 10;
```
- HNSW 대비: 빌드가 빠르고 메모리를 덜 쓰지만 같은 재현율에서 **질의 성능은 낮다**.
- 병렬 빌드는 `max_parallel_maintenance_workers`를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  L["lists 많음"] --> A["군집 작음, 정밀"]
  P["probes 높임"] --> R["재현율 ↑ 속도 ↓"]
```

## 예시
행 50만 개면 lists=500에서 시작해 probes를 10, 20으로 올리며 재현율을 측정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| lists | 군집 개수(빌드 시) |
| probes | 탐색 군집 수(질의 시) |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
