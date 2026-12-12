# pgvector와 DB 선택

> **pgvector**는 PostgreSQL에 **벡터 유사도 검색**을 추가하는 오픈소스 확장이다. 임베딩을 기존 업무 데이터와 **같은 DB에** 저장해 JOIN·트랜잭션·복제·복구를 그대로 쓰면서 "의미가 비슷한 것"을 찾을 수 있다.

## 쉽게 말하면
도서관 목록(업무 DB)에 **"이 책과 분위기가 비슷한 책 찾기" 기능**을 추가하는 것이다. 별도의 새 도서관(전용 벡터 DB)을 짓지 않고 기존 서가 옆에서 바로 유사 도서를 찾는다.

## 자세히
(출처: pgvector GitHub README를 열어 확인, 2026-12-03. 기본값·한도는 버전에 따라 다르다.)
- **장점(README)**: 벡터가 다른 데이터와 같이 있어 **ACID 준수, JOIN, 복제·특정 시점 복구**를 얻는다.
- **벡터 타입**: `vector(n)`(단정밀도, 저장 최대 16,000차원), `halfvec`(반정밀도), `bit`(이진, Hamming·Jaccard), `sparsevec`(희소).
- **거리 연산자**: `<->` L2(유클리드), `<#>` 음수 내적, `<=>` **코사인 거리**(`1 - (a <=> b)`가 코사인 유사도), `<+>` L1, `<~>`/`<%>` Hamming/Jaccard.
- **정확 vs 근사 검색**: 인덱스가 없으면 **정확한 최근접 탐색**(재현율 100%). 근사 인덱스는 재현율을 조금 포기하고 속도를 얻으며, 인덱스를 추가하면 결과가 달라질 수 있다.
- **HNSW vs IVFFlat**
  | 인덱스 | 특징 | 조정 |
  |---|---|---|
  | HNSW | 다층 그래프. 속도-재현율 균형이 좋고 **빈 테이블에도 생성 가능**하지만 빌드가 느리고 메모리를 더 씀 | `m`, `ef_construction`, `hnsw.ef_search`(기본 40) |
  | IVFFlat | 리스트로 분할해 가까운 리스트만 탐색. 빌드가 빠르고 메모리가 적지만 질의 성능은 낮음. **데이터를 적재한 뒤 생성** | `ivfflat.probes`(기본 1), 리스트 수는 100만 행까지 `rows/1000`, 그 이상은 `sqrt(rows)` 권장 |
- **인덱스 가능한 차원**: `vector` 2,000차원까지(HNSW·IVFFlat), `halfvec` 4,000, `bit` 64,000(이진 양자화).
- **예**
```sql
CREATE EXTENSION vector;
CREATE TABLE items (id bigserial PRIMARY KEY, embedding vector(3));
CREATE INDEX ON items USING hnsw (embedding vector_cosine_ops);
SELECT * FROM items ORDER BY embedding <=> '[3,1,2]' LIMIT 5;
SET hnsw.ef_search = 100;   -- 재현율을 높이고 속도는 양보
```
- **DB 선택 관점(일반론)**: 기존에 PostgreSQL을 쓰고 데이터가 수백만 건 규모라면 pgvector가 운영·권한(RLS)·백업을 한곳에 모아 단순하다. 수억~수십억 벡터, 초저지연, 전용 기능이 필요하면 전용 벡터 DB를 검토. 임베딩 모델을 바꾸면 **재색인**이 필요하다 → [임베딩 모델 교체](#embedding-drift).

## 그림으로 보기
```mermaid
flowchart LR
  T["텍스트"] --> E["임베딩 모델"]
  E --> V["vector 컬럼에 저장"]
  Q["질문 임베딩"] --> S["ORDER BY embedding <=> q LIMIT k"]
  V --> S
  S --> R["가까운 행 k개"]
```
```mermaid
flowchart TD
  X["인덱스 없음"] --> X1["정확 검색 · 느림"]
  H["HNSW"] --> H1["빠름 · 메모리 큼"]
  I["IVFFlat"] --> I1["가벼움 · 정확도 낮음"]
```

## 예시
- 사내 FAQ 챗봇: `faq(id, question, answer, embedding vector(1536))`에 임베딩을 저장하고, 사용자 질문 임베딩으로 상위 3개를 검색해 LLM 컨텍스트로 투입(차원은 모델에 맞게).
- 보안: Supabase에서는 [RLS](#rls-row-level-security)로 사용자별 접근을 제어.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pgvector | 기존 PostgreSQL 안에서 벡터 검색 |
| 전용 벡터 DB | 벡터 검색에 특화된 별도 시스템 |
| 정확 검색 | 인덱스 없이 전부 비교(100% 재현율) |
| 근사 검색(ANN) | 인덱스로 빠르게(일부 재현율 희생) |
| [벡터 DB](#vector-db) | 상위 개념 |

## 더 읽을거리
- [pgvector (GitHub)](https://github.com/pgvector/pgvector) — 벡터 타입, 연산자, HNSW·IVFFlat, 예제 SQL(열어서 확인).
