# 스토어 의미 검색

> LangGraph 스토어에 **임베딩 인덱스를 설정**하면, 저장된 기억을 키워드가 아니라 **의미가 비슷한 순서로** 찾을 수 있다. `search`에 `query`를 주면 의미 기반 순위가 적용된다.

## 쉽게 말하면
서랍에서 서류를 꺼낼 때 "매운 거"라고 말하면 "청양고추 좋아함" 메모를 찾아 주는 비서와 같다. 같은 단어가 없어도 뜻이 가까우면 찾는다. 이를 가능하게 하려면 저장할 때 각 메모를 숫자 벡터(임베딩)로도 바꿔 색인해 두어야 한다.

## 자세히
(2026-12-19, LangGraph 공식 문서 "Stores"를 열어 읽고 정리)
- **설정 3요소**: `embed`(임베딩 모델, 예 `init_embeddings("openai:text-embedding-3-small")`), `dims`(차원, 예 1536), `fields`(임베딩할 필드, 예 `["food_preference", "$"]`).
- **항목별 조정**: `put(..., index=["food_preference"])`는 나열한 필드만 임베딩하고, `index=False`는 저장은 하되 검색 대상에서 뺀다.
- **배포 설정**: 같은 키를 `langgraph.json`의 `"store": {"index": {...}}`에 둔다. 문서 예제에서 모델 이름 철자가 `text-embeddings-3-small`과 `text-embedding-3-small`로 달라 **확인이 필요**하다고 표시돼 있었다(정확한 이름은 모델 제공사 문서 기준).
- **검색 사용**: `store.search(namespace, query=..., limit=...)`. `limit` 기본 10, 한도를 넘는 결과는 조용히 잘린다. `query` 없이 호출하면 기본 정렬은 백엔드마다 다르다.
- **비용·품질 고려(일반 논점)**: 임베딩 모델을 바꾸면 기존 벡터와 호환되지 않아 **재색인**이 필요하다. 민감한 필드는 임베딩 대상에서 빼는 것이 안전하다(`fields`/`index` 활용).
- **한계**: 의미 검색은 "비슷한" 것을 찾을 뿐 정확히 맞는 것을 보장하지 않는다. 정확한 조회가 필요하면 key로 직접 `get`한다.

## 그림으로 보기
```mermaid
flowchart LR
    P["put: 기억 저장"] --> E["지정 필드 임베딩"] --> IDX["벡터 인덱스"]
    Q["search(query)"] --> QE["질문 임베딩"] --> IDX --> R["의미 가까운 순 결과"]
```
```mermaid
flowchart TD
    I["항목 저장"] --> A{"index 옵션"}
    A -->|"기본(fields)"| F["설정된 필드 임베딩"]
    A -->|"index=[...]"| S["일부 필드만 임베딩"]
    A -->|"index=False"| N["검색 대상에서 제외"]
```

## 예시
```python
store = InMemoryStore(index={"embed": embeddings, "dims": 1536, "fields": ["text"]})
store.put(("user_1", "memories"), "m1", {"text": "맵고 짠 음식을 좋아함"})
hits = store.search(("user_1", "memories"), query="점심 메뉴 추천", limit=3)
```
(개념 예시, 공식 문서의 예를 단순화)
- 교육 포인트: "개인화 챗봇이 내 취향을 기억하는 법"을 서랍+벡터 비유로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 의미 검색 | 뜻이 가까운 항목 찾기 |
| key 조회(get) | 정확한 키로 하나 꺼내기 |
| [네임스페이스](#store-namespaces) | 검색 범위를 정하는 경로 |
| [RAG](#rag) | 문서를 검색해 답에 쓰는 구조(스토어도 같은 원리) |

## 더 읽을거리
- [LangGraph Stores (공식 문서)](https://docs.langchain.com/oss/python/langgraph/stores.md) — 의미 검색 인덱스 설정과 `index` 옵션.
