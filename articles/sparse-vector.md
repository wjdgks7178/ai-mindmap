# 희소 벡터 (sparsevec)

> pgvector의 `sparsevec`은 **0이 아닌 값만 저장하는 희소 벡터** 타입이다. 형식은 `{인덱스:값,...}/차원수`, 인덱스는 1부터 시작한다.

## 쉽게 말하면
큰 출석부에서 결석한 사람은 적지 않고 출석한 사람의 번호와 값만 적어 두는 것이다.

## 자세히
(pgvector README 직접 확인.)
```sql
CREATE TABLE items (id bigserial PRIMARY KEY, embedding sparsevec(5));
INSERT INTO items (embedding) VALUES ('{1:1,3:2,5:3}/5');
```
- 형식 `{1:1,3:2,5:3}/5` = 5차원 중 1·3·5번 위치에 1·2·3.
- HNSW 인덱싱은 비영 요소 **1,000개까지** 지원(문서).
- 연산자 클래스 `sparsevec_*_ops`.
- 용도(일반 설명): 키워드 가중치 같은 희소 표현을 벡터 DB에 함께 저장해 하이브리드 검색에 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  S["{1:1,3:2,5:3}/5"] --> D["밀집 [1,0,2,0,3]"]
```

## 예시
BM25류 희소 가중치와 밀집 임베딩을 같은 DB에서 함께 질의.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| sparsevec | 0이 아닌 값만 저장 |
| vector | 모든 차원 저장 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
