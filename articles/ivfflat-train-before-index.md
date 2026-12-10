# 데이터 적재 후 인덱스 생성

> IVFFlat은 **테이블에 데이터가 들어간 뒤에 인덱스를 만들어야** 한다. 군집 중심을 데이터로 학습하기 때문이다. HNSW는 빈 테이블에도 만들 수 있다.

## 쉽게 말하면
동네 지도를 구역으로 나누려면 먼저 집들이 지어져 있어야 한다. 집이 없는 빈 땅에는 구역선을 긋기 어렵다.

## 자세히
(pgvector README 직접 확인. "군집 중심을 학습"한다는 원리 설명은 일반 설명이다.)
- 문서: IVFFlat 인덱스는 **데이터가 있는 뒤에** 생성한다.
- HNSW는 **빈 테이블에서도** 만들 수 있다.
- 데이터 분포가 크게 바뀌면 IVFFlat은 인덱스를 다시 만드는 것을 고려한다(일반 관행).
```sql
-- 1) COPY/INSERT로 적재  2) 인덱스 생성
CREATE INDEX ON items USING ivfflat (embedding vector_l2_ops) WITH (lists = 100);
```

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터 적재"] --> C["IVFFlat 인덱스 생성: 군집 중심 학습"]
  E["빈 테이블"] --> H["HNSW는 가능"]
```

## 예시
대량 임베딩 적재 후 IVFFlat 생성, 이후 증분 데이터가 많아지면 재생성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| IVFFlat | 데이터 뒤에 생성 |
| HNSW | 빈 테이블도 OK |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
