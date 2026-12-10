# 연산자 클래스와 연산자 맞추기

> pgvector 인덱스는 **만들 때 지정한 연산자 클래스**와 **쿼리의 거리 연산자가 일치할 때만** 쓰인다. `vector_l2_ops` 인덱스는 `<->` 쿼리용이다.

## 쉽게 말하면
열쇠 구멍 모양(연산자 클래스)이 열쇠(연산자)와 맞아야 문이 열린다.

## 자세히
(pgvector README 직접 확인.)
- 연산자 클래스: `vector_l2_ops`, `vector_ip_ops`, `vector_cosine_ops`, `vector_l1_ops`, `bit_hamming_ops`, `bit_jaccard_ops`. `halfvec_*_ops`, `sparsevec_*_ops`도 있다.
- 짝: `<->`↔l2, `<#>`↔ip, `<=>`↔cosine, `<+>`↔l1.
```sql
CREATE INDEX ON items USING hnsw (embedding vector_cosine_ops);
SELECT * FROM items ORDER BY embedding <=> $1 LIMIT 5; -- 인덱스 사용 가능
SELECT * FROM items ORDER BY embedding <-> $1 LIMIT 5; -- 다른 연산자: 이 인덱스 불가
```
- 확인법: `EXPLAIN`으로 인덱스 스캔 여부를 본다(일반 관행).

## 그림으로 보기
```mermaid
flowchart TD
  I["인덱스: vector_cosine_ops"] --> Q{"쿼리 연산자 &lt;=> ?"}
  Q -->|예| U["인덱스 사용"]
  Q -->|아니오| S["전체 스캔"]
```

## 예시
임베딩이 코사인용이면 `vector_cosine_ops` + `<=>`로 통일.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일치 | 인덱스 사용 |
| 불일치 | 전체 스캔 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
