# L1 거리 (맨해튼)

> pgvector의 **`<+>` 연산자**는 L1(맨해튼) 거리를 계산한다. 각 차원 차이의 절댓값 합이다.

## 쉽게 말하면
바둑판 모양 도시에서 블록을 따라 걸어야 할 거리다. 대각선 지름길이 없다.

## 자세히
(pgvector README 직접 확인.)
- 연산자 `<+>` L1, 연산자 클래스 `vector_l1_ops`.
```sql
CREATE INDEX ON items USING hnsw (embedding vector_l1_ops);
SELECT * FROM items ORDER BY embedding <+> '[3,1,2]' LIMIT 5;
```
- 일반 성질: 이상치 차원 하나가 L2보다 덜 크게 영향을 준다. 용도에 맞는 거리를 임베딩 모델 설명에서 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["차원별 차이 |a_i - b_i|"] --> S["합 = L1 거리"]
```

## 예시
희소하거나 거친 특징 벡터 비교에서 시험해 볼 수 있는 선택지.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| L1 | 절댓값 합 |
| L2 | 제곱합의 제곱근 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
