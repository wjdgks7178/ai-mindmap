# 캐시·키워드 색인 삭제

> RAG 시스템에는 벡터 색인 말고도 **키워드 색인, 답변 캐시, 문서 존재 캐시** 같은 파생 사본이 있다. 벡터 ID만 지우면 다른 검색·응답 경로에 삭제된 내용이 남는다. 문서 단위로 **모든 파생 사본을 함께** 지워야 한다.

## 쉽게 말하면
도서관에서 책을 폐기하면서 서가에서만 빼고, 목록 카드·"자주 찾는 질문 모음집"·직원 메모에는 그대로 두면 손님이 여전히 그 책 내용을 안내받는다. 책이 있던 모든 자리를 찾아 함께 치워야 한다.

## 자세히
(검색 결과 요약과 DEV 글·RAGFlow 이슈·Elasticsearch 삭제 API 문서를 직접 읽음. 키워드(BM25) 색인 삭제와 벡터 색인 동기화의 구체 서술은 읽은 자료에 없었다.)
- **캐시가 삭제 뒤에도 답한다(DEV 글 직접 읽음)**: 의미 기반 답변 캐시는 **이미 삭제된 문서의 내용을 합성한 답**을 계속 돌려줄 수 있다. 글은 **원본 쪽 무효화**를 제안한다: 수집 파이프라인이 청크를 바꾸거나 지울 때 **영향받은 청크 ID를 팬아웃 채널**(예: Redis Pub/Sub 또는 SQS)에 발행한다. 캐시 쪽에는 **청크 ID → 캐시 항목** 역 색인(Redis 집합)이 있어야 하며, 글은 이것이 "부담이지만 말뭉치가 바뀐 뒤 정확성을 보장하는 유일한 방법"이라고 한다. **무효화 작업자는 멱등**이어야 하고(청크 ID가 여러 번 올 수 있음), 이벤트가 유실될 수 있으므로 **TTL 상한 24~72시간**(말뭉치 변경 빈도에 따라)을 안전망으로 둔다. **무효화 지연**(청크 변경부터 항목 삭제까지)의 P99를 감시하라고 하지만 목표값은 주지 않는다. 글은 문서 단위 삭제를 따로 다루지 않으며 청크 ID를 쓰므로, 문서 삭제에는 [사이드카 매핑](#sidecar-chunk-mapping)으로 청크 ID를 먼저 찾아야 한다. 또 의미 캐시는 **바꿔 말한 질의**에도 옛 답을 맞출 수 있어 질의 문자열만 키로 삼아서는 안 된다.
- **실제 사례: RAGFlow(GitHub 이슈 #19071 직접 읽음)**: 문서 존재 캐시(`Dealer._doc_exists_cache`)가 프로세스 전역이고 **삭제 때 무효화되지 않아**, "존재함"으로 캐시된 문서는 TTL(`_DOC_EXISTS_TTL`, **120초**) 동안 계속 존재하는 것으로 취급됐다. 그래서 삭제 문서의 청크가 채팅 답변·인용·검색 테스트에 남을 수 있었다. 제안된 해법은 삭제 경로(`remove_document`, `delete_by_id(s)`, `filter_delete`)에서 캐시 항목을 지우는 것이며, **다중 프로세스 배포에서는 한 작업자의 무효화가 다른 작업자에 닿지 않으므로 짧은 TTL이나 창을 감수**하는 것이 현실적일 수 있다고 적는다. 이후 PR #19671이 논의됐으나 모든 삭제 경로를 덮지는 않았다.
- **키워드 색인(Elasticsearch 삭제 API 문서 직접 읽음)**: `DELETE /{index}/_doc/{id}`로 문서를 지운다. `refresh` 매개변수가 `true`이면 영향받은 샤드를 새로 고쳐 삭제가 **검색에 보이게** 하고 `wait_for`는 새로 고침을 기다리며 `false`는 새로 고침을 하지 않는다. 라우팅을 썼다면 같은 라우팅 값을 줘야 하고, 없는 문서는 404, 삭제도 **버전이 증가**한다(삭제 버전은 `index.gc_deletes` 동안 유지). 문서 페이지는 내부 삭제 방식(삭제 표시·세그먼트 병합)을 설명하지 않는다. 즉 **지우기 요청이 성공해도 검색 가시성은 새로 고침 설정에 달려 있다**는 점을 확인해야 한다.
- **원칙(검색 요약)**: 모든 파생 색인을 **문서 ID 기준으로 함께** 지우고, 조회 시 삭제·tombstone된 원본을 거르는 **안전망**을 둔다. 또 "활성 청크의 원본이 없음", "삭제된 원본이 top-k에 반환됨 → 삭제 전파 실패" 같은 **대조 점검 표**가 제안된다.

## 그림으로 보기
```mermaid
flowchart LR
  DEL["문서 삭제"] --> V["벡터 색인"]
  DEL --> K["키워드 색인"]
  DEL --> C["답변 캐시"]
  DEL --> E["문서 존재 캐시"]
  V --> Done["모두 삭제 확인"]
  K --> Done
  C --> Done
  E --> Done
```
```mermaid
sequenceDiagram
  participant I as 수집 파이프라인
  participant F as 팬아웃 채널
  participant W as 무효화 작업자
  participant R as 청크→캐시 역 색인
  I->>F: 삭제된 청크 ID 발행
  F->>W: 이벤트
  W->>R: 청크 ID로 캐시 항목 조회
  W->>W: 캐시 항목 삭제(멱등)
```

## 예시
```python
# 문서 삭제 시: 청크 ID → 캐시 키 역 색인으로 답변 캐시 무효화
for chunk_id in sidecar.chunks_of(doc_id):
    for key in redis.smembers(f"cache_by_chunk:{chunk_id}"):
        redis.delete(key)
    redis.delete(f"cache_by_chunk:{chunk_id}")
es.delete(index="docs", id=doc_id, refresh="wait_for")     # 키워드 색인
```
- 업무 장면: 폐기된 규정을 벡터 DB에서 지웠는데도 챗봇이 캐시된 옛 답변을 내놓는 일이 없도록 캐시·키워드 색인까지 한 번에 지운다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 캐시·키워드 색인 삭제 | 벡터 외 파생 사본까지 지움 |
| [사이드카 청크 매핑](#sidecar-chunk-mapping) | 문서→청크 ID를 찾는 설계(캐시 역 색인과 짝) |
| [유령 임베딩 감사](#ghost-embedding-audit) | 남았는지 표본으로 확인 |
| TTL 안전망 | 이벤트 유실에 대비해 캐시 수명을 제한 |

## 더 읽을거리
- [Semantic Cache Poisoning in RAG Pipelines (DEV)](https://dev.to/neeraj_singhi_golang/semantic-cache-poisoning-in-rag-pipelines-embedding-collision-staleness-windows-and-the-cache-2m12) — 팬아웃 무효화·역 색인·TTL(직접 읽음).
- [RAGFlow 이슈 #19071](https://github.com/infiniflow/ragflow/issues/19071) — 존재 캐시가 TTL 동안 삭제 문서를 유지한 사례(직접 읽음).
- [Delete document API (Elasticsearch)](https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-delete) — `refresh` 옵션과 버전(직접 읽음).
