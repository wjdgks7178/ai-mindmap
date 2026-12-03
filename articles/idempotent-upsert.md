# 멱등 upsert

> **upsert**는 "있으면 덮어쓰고 없으면 새로 넣는" 쓰기이고, **멱등(idempotent)**은 "같은 요청을 몇 번 보내도 결과가 한 번 보낸 것과 같다"는 성질이다. 같은 ID로 덮어쓰면 재시도나 중복 전달이 일어나도 데이터가 중복되지 않는다.

## 쉽게 말하면
엘리베이터 1층 버튼을 열 번 눌러도 1층에 한 번만 간다. 버튼 누름은 멱등이다. 반대로 "커피 한 잔 추가" 버튼을 열 번 누르면 열 잔이 된다. 데이터를 쓸 때 앞의 버튼처럼 만들어 두면 네트워크 오류로 같은 메시지가 두 번 와도 안전하다.

## 자세히
- **Qdrant(공식 문서 직접 읽음)**: 같은 ID의 점을 다시 올리면 **덮어쓴다**. 교체될 때 기존 점이 먼저 삭제되고 **지정한 벡터만 가진 새 점**이 들어가므로, 빠뜨린 벡터는 null이 된다(일부 벡터만 바꾸려면 벡터 업데이트 API). ID는 **부호 없는 64비트 정수나 UUID**. 문서는 "점 로딩을 포함해 Qdrant의 모든 API는 멱등"이라고 쓰며, **정확히 한 번(exactly-once) 전달을 보장하지 않는 메시지 큐**와 쓸 때 도움이 된다고 한다. 일괄 업로드(한 호출에 여러 점)와 파이썬 클라이언트의 병렬·재시도 지원이 있다. **v1.17.0 이상**에서는 갱신 모드가 있어 `upsert`(기본: 없으면 삽입·있으면 갱신), `insert_only`(없을 때만 삽입), `update_only`(있을 때만 갱신)를 고를 수 있다. (페이지 앞 10만 자만 읽었다.)
- **Pinecone(공식 문서 직접 읽음)**: 이미 있는 `_id`로 upsert하면 **문서 전체가 교체**된다(일부 필드만 바꾸려면 update). 요청당 문서 한도 1,000개(스키마가 `embed`·`sparse_embed`를 쓰면 96개), 요청 크기 2MB, 문서 2MB, 레코드 ID 길이 512자. 문서는 "멱등"이라는 단어를 쓰지 않지만 **같은 ID로 다시 보내면 중복이 아니라 덮어쓰기**가 된다. 존재하지 않는 네임스페이스에 upsert하면 만들어지고 기본은 `"__default__"`. 대량(1,000만 건 이상)은 upsert 대신 import를 권한다.
- **멱등이 되려면 ID가 안정적이어야 한다(일반 원칙)**: ID를 무작위로 새로 만들면(UUID v4 등 매번 생성) 같은 청크가 두 번 들어간다. 문서ID+청크 순번이나 **내용 해시로 ID를 정하면** 같은 내용은 같은 ID를 얻어 덮어쓰기가 된다. → [안정적 청킹 알고리즘](#stable-chunking-algorithm), [청크 내용 해시](#chunk-content-hash).
- **함정**: ① 덮어쓰기는 **옛 값을 지운다**(Qdrant의 빠진 벡터는 null). ② 순서가 뒤바뀐 중복 전달이면 **옛 버전이 새 버전을 덮을 수** 있어 버전 가드가 필요하다([버전 가드 upsert](#version-guarded-upsert)). ③ 문서가 줄어들어 청크 수가 줄었을 때는 upsert만으로 **남은 옛 청크가 삭제되지 않는다**.

## 그림으로 보기
```mermaid
flowchart LR
  M["메시지: 청크 c42 업로드"] --> U["upsert id=c42"]
  M2["같은 메시지 재전달"] --> U
  U --> R["저장소에는 c42가 하나"]
```
```mermaid
flowchart TD
  I["ID 전략"] --> A["무작위 UUID 매번 생성"]
  I --> B["문서ID+순번 또는 내용 해시"]
  A --> A1["재전달 시 중복 생성"]
  B --> B1["재전달 시 덮어쓰기 → 멱등"]
```

## 예시
```python
# 내용 해시로 ID를 정해 멱등하게
import hashlib
def point_id(doc_id, chunk_text):
    return hashlib.sha256(f"{doc_id}:{chunk_text}".encode()).hexdigest()[:32]  # UUID 형식으로 바꿔 쓰기도 함
client.upsert("docs", points=[PointStruct(id=point_id(d, c), vector=v, payload=p)])
```
- 업무 장면: 메시지 큐가 같은 문서 갱신 이벤트를 두 번 전달해도 벡터 DB에 청크가 중복으로 쌓이지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 멱등 upsert | 같은 ID로 덮어써 중복 방지 |
| insert | 이미 있으면 실패하거나 중복 생성 |
| update_only | 있을 때만 갱신(Qdrant v1.17.0+) |
| [안정적 청킹](#stable-chunking-algorithm) | 같은 문서가 같은 청크 ID를 얻게 하는 전제 |

## 더 읽을거리
- [Points (Qdrant 문서)](https://qdrant.tech/documentation/manage-data/points/) — 덮어쓰기·멱등·갱신 모드(직접 읽음, 앞 10만 자).
- [Upsert data (Pinecone 문서)](https://docs.pinecone.io/guides/index-data/upsert-data) — 문서 교체·배치 한도(직접 읽음).
