# L2 거리 (유클리드)

> pgvector의 **`<->` 연산자**는 두 벡터 사이의 L2(유클리드) 거리를 계산한다. 값이 작을수록 가깝다.

## 쉽게 말하면
지도에서 두 지점 사이의 직선거리를 재는 것이다.

## 자세히
(pgvector README 직접 확인.)
```sql
SELECT * FROM items ORDER BY embedding <-> '[3,1,2]' LIMIT 5;
CREATE INDEX ON items USING hnsw (embedding vector_l2_ops);
```
- 연산자: `<->` L2, `<#>` 음의 내적, `<=>` 코사인 거리, `<+>` L1, `<~>` 해밍(비트), `<%>` 자카드(비트).
- 연산자 클래스 `vector_l2_ops`는 L2용 인덱스에 쓴다. 쿼리 연산자와 인덱스 클래스가 **맞아야** 인덱스가 사용된다([연산자 클래스 맞추기](#operator-class-matching)).
- 임베딩이 정규화돼 있으면 L2·코사인·내적의 순위가 비슷해지는 경우가 많다(일반 수학적 성질).

## 그림으로 보기
```mermaid
flowchart LR
  A["쿼리 벡터"] --> D["&lt;-> L2 거리"]
  D --> O["가까운 순 정렬 LIMIT k"]
```

## 예시
```sql
SELECT id FROM docs ORDER BY embedding <-> $1 LIMIT 10;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| L2 | 직선거리 |
| [내적](#inner-product-similarity) | 방향·크기 반영 |
| 코사인 | 방향만 반영 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
