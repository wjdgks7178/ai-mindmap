# IVFFlat lists 경험칙

> pgvector IVFFlat 인덱스의 `lists`(군집 수)는 **행 수 100만 이하면 약 rows/1000, 100만 초과면 약 √rows**로 시작하라는 경험칙.

## 쉽게 말하면
도서관 책을 구역(lists)으로 나눠 두고, 검색할 때 가까운 몇 구역만 뒤진다. 구역이 너무 적으면 한 구역이 커서 느리고, 너무 많으면 구역 경계에서 놓칠 수 있다. 시작점을 정하는 공식이 이것이다.

## 자세히
(pgvector README, 2026-12-16 확인.)
- 시작값: 100만 행까지는 **rows/1000**, 그 이상은 **√rows**. 예(직접 계산): 50만 행 → 약 500, 400만 행 → 약 2,000.
- 검색 시 `ivfflat.probes`가 몇 개 군집을 볼지 정한다. 기본값 −1은 **√lists**. 예: lists=500이면 probes ≈ 22. `SET ivfflat.probes = 10;`으로 조정하며 **probes↑ = 재현율↑, 속도↓**.
- 튜닝 방법(일반 권고): 재현율 목표를 정해 probes를 올려 가며 측정한다. 데이터가 크게 바뀌면 인덱스를 다시 만든다(IVFFlat은 데이터가 있는 상태에서 만드는 것이 낫다고 알려져 있으나 README의 해당 문장은 이번에 확인하지 않음).
- 연산자 클래스는 쿼리 연산자와 일치해야 인덱스가 쓰인다([연산자 목록](#vector-distance-operators-list)).

## 그림으로 보기
```mermaid
flowchart TD
  R["행 수"] --> C{"100만 이하?"}
  C -->|"예"| A["lists ≈ rows/1000"]
  C -->|"아니오"| B["lists ≈ √rows"]
  A --> P["probes 기본 √lists<br/>재현율↔속도 조절"]
  B --> P
```

## 예시
```sql
CREATE INDEX ON items USING ivfflat (embedding vector_l2_ops) WITH (lists = 500);
SET ivfflat.probes = 10;
```

## 헷갈리는 것과 비교
| 설정 | 의미 |
|---|---|
| lists | 인덱스 생성 시 군집 수 |
| probes | 검색 시 살펴볼 군집 수 |
| HNSW ef_search | HNSW의 검색 폭(다른 인덱스) |

## 더 읽을거리
- [pgvector README](https://github.com/pgvector/pgvector) — lists·probes 설명.
