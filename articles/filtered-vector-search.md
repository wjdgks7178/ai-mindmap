# 필터가 있는 벡터 검색

> 벡터 검색에 `WHERE` 조건이 붙으면 **근사 인덱스가 필터 후 결과를 충분히 못 돌려줄 수 있다**. pgvector는 B-트리·부분 인덱스·파티셔닝 같은 대안을 안내한다.

## 쉽게 말하면
"서울 지점 책 중에서 가장 비슷한 것"을 찾을 때, 전체에서 비슷한 책을 먼저 고르고 서울 책만 남기면 결과가 모자랄 수 있다.

## 자세히
(pgvector README 직접 확인.)
- 필터의 선택도가 **낮을 때**(소수 행만 통과)는 필터 열의 **B-트리 인덱스**로 정확 검색이 가능하다.
- 구분되는 값이 **몇 개뿐**이면 부분 인덱스: `CREATE INDEX ... WHERE (category_id = 123)`.
- 값이 **많으면** 파티셔닝.
- 거리 필터에 HNSW를 쓸 때는 `MATERIALIZED` CTE로 가까운 항목을 먼저 뽑고 바깥에서 거리 조건을 적용한다.
```sql
WITH nearest AS MATERIALIZED (SELECT id, embedding <-> '[1,2,3]' AS distance FROM items ORDER BY distance LIMIT 5)
SELECT * FROM nearest WHERE distance < 5 ORDER BY distance;
```
- RAG에서는 [권한 필터](#rag-permission-filter)도 이런 필터이므로 재현율 저하를 시험해야 한다(일반 응용).

## 그림으로 보기
```mermaid
flowchart TD
  F{"필터 선택도"} -->|낮음| B["B-트리로 정확 검색"]
  F -->|값 적음| P["부분 인덱스"]
  F -->|값 많음| T["파티셔닝"]
```

## 예시
테넌트 ID로 파티셔닝하고 파티션 안에서 벡터 인덱스를 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 후필터 | 결과 부족 위험 |
| 부분 인덱스·파티션 | 필터와 인덱스 결합 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
