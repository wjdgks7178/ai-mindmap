# 스토어 네임스페이스

> LangGraph 스토어에서 **네임스페이스는 문자열 튜플로 된 "폴더 경로"**다. 예: `(user_id, "memories")`. 같은 `user_id`라면 새 대화(스레드)에서도 같은 기억에 접근할 수 있다.

## 쉽게 말하면
회사 서류함의 "고객 A / 선호도" 서랍과 같다. 서랍 이름(네임스페이스)과 서류 번호(key)로 문서를 넣고 꺼낸다. 서랍 이름을 고객별로 나누면 다른 고객의 서류와 섞이지 않고, 대화창을 새로 열어도 같은 고객 서랍을 열 수 있다.

## 자세히
(2026-12-19, LangGraph 공식 문서 "Stores"를 열어 읽고 정리)
- **정의**: 네임스페이스는 임의 길이의 문자열 튜플이며 사용자별일 필요는 없다. `store.search`는 접두어 네임스페이스로 검색하면 **더 깊은 하위 네임스페이스도** 매칭한다.
- **쓰기·검색**: `store.put(namespace, key, value)`로 dict 값을 key 아래 저장(비동기는 `aput`). `store.search(namespace)`는 `limit`(기본 10)까지 항목을 돌려주며, `query`를 주면 **의미 기반 순위**가 적용된다. 한도 이후 결과는 조용히 잘리고 기본 정렬은 백엔드마다 다르다.
- **user_id 예**: `Context` 데이터클래스의 `user_id`로 `(user_id, "memories")`를 만들어, 한 노드는 `runtime.store.aput(...)`로 쓰고 다른 노드는 `runtime.store.asearch(namespace, query=..., limit=3)`로 찾아 모델 호출에 쓴다. 같은 `user_id`의 새 스레드가 같은 기억을 쓴다.
- **의미 검색 설정**: `embed`(임베딩 모델), `dims`(차원, 예 1536), `fields`(임베딩할 필드)를 지정한다. 항목별로 `index=["필드"]`로 일부만, `index=False`로 검색 대상에서 제외. 문서의 예제에 모델 철자가 `text-embeddings-3-small`과 `text-embedding-3-small`로 달라 확인이 필요하다고 표시돼 있었다.
- **운영**: `InMemoryStore`는 개발·테스트용. 프로덕션은 `PostgresStore`·`MongoDBStore`·`RedisStore`·`UpstashStore` 같은 영속 백엔드를 권한다. 에이전트 서버에서는 자동 처리된다. TTL(만료)은 이 문서에 나와 있지 않다.
- **설계 팁**: 사용자별·조직별·용도별로 `(org_id, user_id, "preferences")`처럼 계층을 두면 검색 범위와 삭제 범위를 정하기 쉽다(제안). 개인정보 삭제 요청에 대비해 네임스페이스로 한 번에 지울 수 있게 설계한다.

## 그림으로 보기
```mermaid
flowchart TD
    NS1["(user_1, memories)"] --> I1["key: 음식 선호"]
    NS1 --> I2["key: 언어 설정"]
    NS2["(user_2, memories)"] --> I3["key: 음식 선호"]
```
```mermaid
flowchart LR
    T1["스레드 1"] --> S["스토어: (user_id, memories)"]
    T2["스레드 2(새 대화)"] --> S
```

## 예시
```python
namespace = (user_id, "memories")
await runtime.store.aput(namespace, "pref-1", {"food": "매운 음식 선호"})
hits = await runtime.store.asearch(namespace, query="점심 추천", limit=3)
```
(문서 예시를 단순화한 것)
- 교육 포인트: "기억은 어디에, 누구 것으로, 어떤 이름표로 저장하나"를 정하는 것이 메모리 설계의 첫걸음.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 네임스페이스 | 스토어 안의 폴더 경로(튜플) |
| thread_id | 대화 한 줄기를 가리키는 체크포인트 키 |
| [LangGraph 스토어](#langgraph-store) | 스레드를 넘는 장기 메모리 저장소 |
| [상태 vs 메모리](#state-vs-memory) | 스레드 안 상태 vs 스레드 넘는 기억 |

## 더 읽을거리
- [LangGraph Stores (공식 문서)](https://docs.langchain.com/oss/python/langgraph/stores.md) — 네임스페이스·put/search·의미 검색 설정.
- [LangGraph Persistence (공식 문서)](https://docs.langchain.com/oss/python/langgraph/persistence) — 체크포인터와 스토어의 역할 분담.
