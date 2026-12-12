# pgvector

> pgvector는 **PostgreSQL에 `vector` 자료형과 거리 연산자·HNSW/IVFFlat 색인을 더해, 기존 DB 안에서 벡터 유사도 검색을 하게 해 주는 오픈소스 확장**이다.

## 쉽게 말하면
새 창고(전용 벡터 DB)를 지을 필요 없이, 이미 쓰는 서랍장(PostgreSQL)에 "의미로 찾기" 서랍을 하나 더 다는 것이다. 기존 표와 조인하고 SQL로 필터를 걸 수 있다.

## 자세히
(GitHub pgvector/pgvector README 직접 읽음, 2026-12-12.)
- **설치**: Postgres 15+ 지원. `make && make install` 또는 Docker·Homebrew·APT·Yum 패키지. 데이터베이스마다 `CREATE EXTENSION vector;` 한 번.
- **열과 삽입**: `CREATE TABLE docs (id bigserial PRIMARY KEY, emb vector(3));`
- **거리 연산자**: `<->` L2, `<#>` 음의 내적, `<=>` 코사인 거리(1에서 빼면 유사도), `<+>` L1, `<~>` 해밍, `<%>` 자카드(비트 벡터).
- **검색**: `ORDER BY emb <-> '[3,1,2]' LIMIT 5`. **색인이 없으면 정확 검색**이다.
- **HNSW**([설명](#hnsw-index)): 속도·재현율이 좋지만 빌드 시간·메모리가 더 든다. 빈 테이블에도 생성 가능. `m=16, ef_construction=64`, 질의 때 `hnsw.ef_search`(기본 40)를 올리면 재현율↑ 속도↓.
- **IVFFlat**: 리스트로 나눠 가까운 리스트만 탐색. 빌드 빠르고 메모리 적지만 같은 재현율에서 질의 성능이 낮다. **데이터를 넣은 뒤** 생성. lists는 100만 행까지 `rows/1000`, 그 이상은 `sqrt(rows)`. `ivfflat.probes` 기본 `sqrt(lists)`.
- **차원 한도**: `vector` 저장 16,000 / 색인 2,000, `halfvec` 색인 4,000, `bit` 64,000. 더 높으면 반정밀·이진 양자화([곱 양자화](#product-quantization) 계열 아이디어)나 부분 벡터 색인.
- **주의**: NULL 벡터는 색인되지 않음. 색인을 만든 뒤 결과가 적게 나오면 스캔 한도나 probes 부족이 흔한 원인. 색인 사용 여부는 `EXPLAIN`으로 확인(거리 연산자 오름차순 `ORDER BY` + `LIMIT` 필요).

## 그림으로 보기
```mermaid
flowchart LR
  T["테이블: id, 본문, emb vector"] --> I["HNSW 또는 IVFFlat 색인"]
  Q["질의 임베딩"] --> S["ORDER BY emb <=> 질의 LIMIT k"]
  I --> S
  S --> R["상위 k 행"]
```
```mermaid
flowchart TD
  X["색인 없음: 정확 검색, 느림"] --> Y["IVFFlat: 빠른 빌드"]
  X --> Z["HNSW: 높은 재현율"]
```

## 예시
```sql
CREATE INDEX ON docs USING hnsw (emb vector_cosine_ops);
SELECT id FROM docs WHERE dept='hr' ORDER BY emb <=> '[0.1,0.2,0.3]' LIMIT 5;
```
부서 필터와 벡터 순위를 한 SQL에서 처리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pgvector | 기존 Postgres 안에서 벡터 검색 |
| 전용 [벡터 DB](#vector-database) | 규모·기능 특화 서비스 |
| [Faiss](#faiss-library) | 라이브러리(SQL 없음) |

## 더 읽을거리
- [pgvector/pgvector](https://github.com/pgvector/pgvector) — 설치·색인·차원 한도, 직접 읽음.
