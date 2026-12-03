# 벡터 메타 저장소

> 벡터 DB 안의 페이로드(메타데이터)만 믿지 않고, **벡터 ID·내용 해시·임베딩 모델·문서 ID 같은 관리 정보를 외부 데이터베이스(예: Postgres)에 따로 기록**해 두는 설계다. 삭제·감사·재색인을 쉽게 한다.

## 쉽게 말하면
도서관 목록 카드(벡터 DB)에도 간단한 표시는 있지만, 대출 기록·폐기 이력·구입 날짜는 **별도 관리 대장**에 적어 둔다. 카드가 낡거나 엉뚱한 서랍에 들어가도 대장을 보면 책이 어디에 있었는지 알 수 있다.

## 자세히
(pgvector 저장소 README와 Qdrant 페이로드 문서를 직접 읽음. 외부 메타 저장소를 쓰는 일반 구조는 앞의 청크 해시·사이드카 매핑 노드에서 읽은 블로그 설계를 따른다.)
- **왜 따로 두나(블로그 설계, [청크 내용 해시](#chunk-content-hash)·[사이드카 매핑](#sidecar-chunk-mapping))**: 벡터 point ID 목록·`content_hash`·`embedding_model`·`embedding_timestamp`·문서→청크 매핑을 Postgres·DynamoDB 같은 **외부 저장소**에 두면 조회·감사·삭제 대상 확인이 쉽다. 벡터 DB는 검색에 특화돼 있어 이런 관리 질의(예: 모델별 개수, 문서별 청크)에는 불편할 수 있다.
- **방법 1: 벡터도 Postgres에(pgvector README 직접 읽음)**: "벡터를 나머지 데이터와 함께 저장하라"며 **ACID 준수, 시점 복구, JOIN**을 장점으로 든다. 일반 표에 다른 열과 함께 두고 `WHERE`·조인으로 메타데이터를 필터링한다. 쓰기는 WAL을 통해 복제·시점 복구가 가능하다. 인덱스: **HNSW**는 속도·재현율 절충이 IVFFlat보다 좋지만 구축이 느리고 메모리를 더 쓰며 빈 표에서도 만들 수 있고, **IVFFlat**은 구축이 빠르고 메모리가 적지만 질의 성능이 낮으며 데이터가 있을 때 만드는 것이 좋다. **주의**: 필터링은 근사 인덱스를 훑은 **뒤** 적용되므로 선택적인 `WHERE`는 요청한 개수보다 적게 반환할 수 있다. 필터 값이 몇 종류뿐이면 부분 인덱스를, 반복 인덱스 스캔(`hnsw.iterative_scan`, `ivfflat.iterative_scan`)을 켜면 필요한 개수가 찰 때까지 더 훑는다.
- **방법 2: 벡터 DB 페이로드 + 외부 대장(Qdrant 페이로드 문서 직접 읽음)**: 페이로드는 벡터와 함께 JSON으로 저장되고 형식은 정수·실수·불리언·키워드·지리·날짜시간(v1.8.0+)·uuid(v1.11.0+)와 배열이다. **벡터를 다시 올리지 않고** 페이로드만 갱신할 수 있다: `set payload`(준 키만 갱신), `overwrite payload`(전체 교체), 키 삭제, 전체 삭제(요청에 벡터 필드가 없다). 필터에 쓰는 필드는 **페이로드 인덱스**를 만들어야 하고 가장 좁혀 주는 필드를 인덱싱하라고 한다. 즉 가벼운 필터 정보는 페이로드에 두고, 감사·삭제·재색인용 정보는 외부 대장에 두는 분업이 가능하다.
- **외부 대장의 일관성(일반 원칙)**: 대장과 벡터 DB가 어긋나면 [이중 쓰기](#dual-write-pattern) 문제가 생기므로, 대장을 **진실의 원천**으로 두고 벡터 DB를 거기서 파생시키거나 정기 **대조(reconciliation)**를 한다. 안정 ID와 [멱등 upsert](#idempotent-upsert)를 쓴다.
- **선택 기준(일반)**: 소규모·트랜잭션이 중요하면 pgvector, 대규모·고성능 벡터 검색이 중요하면 전용 벡터 DB + 외부 대장.

## 그림으로 보기
```mermaid
flowchart LR
  I["수집 파이프라인"] --> L["외부 대장(Postgres)<br/>point_id·doc_id·hash·model"]
  I --> V["벡터 DB<br/>벡터 + 가벼운 페이로드"]
  L -.->|"대조·삭제 대상 조회"| V
```
```mermaid
flowchart TD
  Q["어디에 저장?"] --> P["pgvector: 한 DB, ACID·JOIN"]
  Q --> S["전용 벡터 DB + 외부 대장"]
  P --> P1["주의: 필터는 근사 인덱스 뒤에 적용"]
  S --> S1["주의: 두 곳 일관성 대조 필요"]
```

## 예시
```sql
CREATE TABLE chunks (
  chunk_id text PRIMARY KEY,
  doc_id text NOT NULL,
  content_hash text NOT NULL,
  embedding_model text NOT NULL,
  embedded_at timestamptz NOT NULL,
  embedding vector(1024)
);
SELECT embedding_model, count(*) FROM chunks GROUP BY 1;   -- 관리 질의
```
- 업무 장면: 모델 교체 진행률(모델별 청크 수)과 문서 삭제 대상 청크를 대장에서 한 번에 조회한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 외부 메타 저장소 | 관리 정보를 별도 DB에 기록 |
| 벡터 페이로드 | 벡터와 함께 저장하는 메타데이터(검색 필터용) |
| [사이드카 청크 매핑](#sidecar-chunk-mapping) | 문서→청크 ID 대응 표(대장의 한 구성) |
| [벡터 모델 태깅](#embedding-vector-model-tagging) | 모델 정보를 벡터에 기록 |

## 더 읽을거리
- [pgvector (GitHub)](https://github.com/pgvector/pgvector) — 벡터와 메타데이터를 한 DB에, 필터링 주의(직접 읽음).
- [Payload (Qdrant 문서)](https://qdrant.tech/documentation/manage-data/payload/) — 페이로드 형식·갱신·인덱스(직접 읽음).
