# IVFFlat 인덱스

> 벡터들을 **여러 묶음(lists)으로 미리 나눠 두고**, 질의가 오면 가장 가까운 묶음 몇 개(probes)만 뒤져서 근사 최근접 이웃을 빠르게 찾는 인덱스다. pgvector에서 `ivfflat`으로 만든다.

## 쉽게 말하면
도서관 책을 주제별 서가(리스트) 100개로 나눠 둔다. 질문이 오면 모든 서가를 뒤지는 대신 가장 관련 있어 보이는 서가 1~10개만 본다. 빠르지만, 정답이 옆 서가에 있으면 놓칠 수 있다. 몇 개를 볼지(probes)가 속도와 정확도의 다이얼이다.

## 자세히
(출처: pgvector README를 열어 확인, 2026-12-05. 값은 해당 시점의 문서 기준.)
- **생성**: `CREATE INDEX ON items USING ivfflat (embedding vector_l2_ops) WITH (lists = 100);`
  - 연산자 클래스: `vector_l2_ops`, `vector_ip_ops`, `vector_cosine_ops`, `bit_hamming_ops`(halfvec는 `halfvec_*_ops`).
  - 차원 한도: `vector` 2,000, `halfvec` 4,000, `bit` 64,000.
- **lists 고르기**: 100만 행까지는 `행 수/1000`, 그 이상은 `sqrt(행 수)`.
- **probes**: 기본값 `ivfflat.probes = 1`. 시작점으로 `sqrt(lists)`를 권한다. 올릴수록 재현율↑, 속도↓. 리스트 수와 같게 하면 정확 검색이 되며 플래너가 인덱스를 건너뛴다. 세션/트랜잭션 단위로 `SET`·`SET LOCAL` 가능.
- **언제 만드나**: 인덱스가 기존 행으로 **학습(클러스터링)**하므로 **데이터를 넣은 뒤** 만든다. 데이터가 적을 때 만든 인덱스는 결과가 모자라게 나올 수 있어 다시 만든다.
- **HNSW와 비교**: IVFFlat은 빌드가 빠르고 메모리를 적게 쓰지만, 속도–재현율 균형은 [HNSW](#hnsw-index)가 더 좋다. HNSW는 빈 테이블에도 만들 수 있다.
- **빌드 속도**: `max_parallel_maintenance_workers`(기본 2)를 올려 병렬 빌드.

## 그림으로 보기
```mermaid
flowchart TD
  D["전체 벡터"] --> K["k-means로 lists개 묶음"]
  K --> L1["리스트 1"]
  K --> L2["리스트 2"]
  K --> L3["리스트 N"]
  Q["질의 벡터"] --> C["가까운 중심 probes개 선택"]
  C --> S["선택한 리스트 안에서만 정확 비교"]
```
```mermaid
flowchart LR
  P["probes 증가"] --> R["재현율 ↑"]
  P --> T["지연 시간 ↑"]
```

## 예시
```sql
-- 데이터 적재 후
CREATE INDEX ON docs USING ivfflat (embedding vector_cosine_ops) WITH (lists = 500);  -- 약 50만 행
SET ivfflat.probes = 20;   -- sqrt(500) 근처에서 시작
SELECT id FROM docs ORDER BY embedding <=> '[0.1,0.2,...]' LIMIT 5;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| IVFFlat | 묶음 분할, 빌드 빠름·메모리 적음, 학습 필요 |
| [HNSW](#hnsw-index) | 다층 그래프, 질의 성능 우수·빌드 느림 |
| 정확 검색 | 인덱스 없이 전부 비교, 재현율 100% |
| [근사 최근접 이웃](#approximate-nearest-neighbor) | IVFFlat이 속하는 큰 개념 |
| [k-means](#k-means) | 묶음을 만드는 원리(일반 지식) |

## 더 읽을거리
- [pgvector README](https://github.com/pgvector/pgvector) — IVFFlat 생성·lists·probes·HNSW 비교(열어 확인).
