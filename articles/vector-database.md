# 벡터 데이터베이스

> 벡터 데이터베이스는 **텍스트·이미지·음성을 숫자 벡터(임베딩)로 저장하고, 질의와 의미가 가까운 항목을 근사 최근접 이웃(ANN) 알고리즘으로 빠르게 찾는 데이터베이스**다.

## 쉽게 말하면
일반 DB는 "이름이 정확히 홍길동인 행"을 찾는다. 벡터 DB는 **"이 문장과 뜻이 비슷한 문서"** 를 찾는다. 도서관 책을 주제별 3차원 지도에 찍어 두고, 질문이 찍힌 자리 근처 책을 꺼내 주는 셈이다.

## 자세히
(Wikipedia "Vector database" 직접 읽음, 2026-12-12.)
- **저장**: 항목마다 벡터 하나. 특징 추출·워드 임베딩·딥러닝으로 만들며, 비슷한 항목이 가까운 벡터가 되도록 한다.
- **색인 기법**: [HNSW](#hnsw-index), 지역 민감 해싱(LSH)·스케치, [곱 양자화(PQ)](#product-quantization), 역파일(IVF). 문서는 HNSW 기반 구현이 최근 벤치마크에서 상위권이라 하며, 기법을 조합할 수 있다고 한다.
- **함께 쓰는 기능**: 메타데이터 필터, 어휘(키워드) 검색([하이브리드](#hybrid-search)), 그래프 검색, 멀티모달 검색.
- **용도**: 유사도·의미·멀티모달 검색, 추천, 객체 검출, **RAG**(문서를 임베딩해 저장 → 질문을 임베딩해 관련 문서를 찾아 LLM 컨텍스트에 추가).
- **제품(문서 표)**: Chroma, Milvus, Pinecone, Qdrant, Weaviate, LanceDB 등 전용 제품과 Elasticsearch, OpenSearch, Redis Stack, MongoDB Atlas, Postgres+pgvector, Oracle 등 기존 DB의 확장.
- 라이브러리인 [Faiss](#faiss-library)와 달리 저장·필터·API까지 제공하는 것이 보통이다(일반 설명).

## 그림으로 보기
```mermaid
flowchart LR
  D["문서"] --> E["임베딩 모델"]
  E --> V["벡터 DB에 저장+ANN 색인"]
  Q["질문"] --> E2["같은 임베딩 모델"]
  E2 --> S["가까운 벡터 검색"]
  V --> S
  S --> L["LLM 컨텍스트에 문서 추가"]
```
```mermaid
flowchart TD
  A["전용 벡터 DB: Pinecone·Qdrant 등"] --- C["선택"]
  B["기존 DB 확장: pgvector·Elasticsearch"] --- C
```

## 예시
- 사내 규정 PDF를 문단별로 임베딩해 저장하고, 직원 질문에 맞는 문단 3개를 찾아 LLM에 넘기는 RAG.
- 이미 PostgreSQL을 쓰는 소규모 팀은 pgvector로 시작해 규모가 커지면 전용 DB를 검토(일반적 선택 방식).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 벡터 DB | 벡터 저장+ANN 검색+필터 |
| 관계형 DB | 정확 일치·조인 중심 |
| [Faiss](#faiss-library) | 검색 라이브러리(DB 기능 없음) |
| 검색엔진(Elasticsearch) | 키워드 중심, 벡터 기능도 추가됨 |

## 더 읽을거리
- [Vector database — Wikipedia](https://en.wikipedia.org/wiki/Vector_database) — 정의·기법·제품 목록, 직접 읽음.
