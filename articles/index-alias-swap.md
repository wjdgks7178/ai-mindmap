# 별칭 원자 교체

> 서비스는 항상 **별칭(alias) 이름**으로 검색 인덱스를 부르게 하고, 새 인덱스를 다 만든 뒤 **별칭이 가리키는 곳을 한 번의 요청으로 바꾸는** 전환 방식이다. 사용자는 끊김을 보지 못한다.

## 쉽게 말하면
식당에서 손님에게는 "오늘의 메뉴판"이라는 이름만 보여 준다. 주방은 뒤에서 새 메뉴판을 완성해 두고, 때가 되면 테이블 위 메뉴판을 한 번에 바꿔 놓는다. 손님이 "반쯤 바뀐" 메뉴판을 보는 일은 없다.

## 자세히
- **Elasticsearch `POST /_aliases`(공식 API 문서 직접 읽음)**: 한 요청에 여러 동작을 담는다. `add`(별칭에 인덱스 추가, 없으면 별칭 생성), `remove`(별칭에서 제거), `remove_index`(같은 요청에서 인덱스 삭제). `remove_index`는 배열 위치와 상관없이 **항상 먼저 실행**된다. 문서 제목이 "atomically"라고 말하지만 롤백 동작은 명시하지 않는다. 또 일부 동작이 실패하면 **HTTP 200과 `errors: true`**가 오고 동작별 결과가 따로 나오니(예: 없는 별칭 `remove`는 그 동작만 404), 상태 코드만 믿지 말고 `errors`와 `action_results`를 확인해야 한다.
- **Qdrant 컬렉션 별칭(공식 문서 직접 읽음)**: 별칭은 컬렉션의 또 다른 이름이라 컬렉션처럼 질의할 수 있다. 문서는 "별칭 변경은 원자적으로 일어나므로 동시 요청이 영향받지 않는다"고 쓴다. `POST /collections/aliases` 한 요청에 `delete_alias`와 `create_alias`를 같이 보내 `production_collection`을 새 컬렉션으로 옮긴다. 순서는 ① 뒤에서 새 컬렉션 생성·채우기(옛 것은 계속 서비스) ② 별칭 교체 ③ 클라이언트는 같은 별칭을 그대로 사용. 롤백과 별칭이 없을 때의 동작은 문서에서 확인하지 못했다.
- **전환 순서(일반 원칙)**: 새 인덱스 구축 → 데이터 채우기 → 품질 점검([골든 쿼리](#golden-query-regression)) → 별칭 교체 → 옛 인덱스를 한동안 보존 → 문제 없으면 삭제. 되돌리기는 별칭을 옛 인덱스로 다시 돌리면 된다.
- **주의**: 별칭 교체는 **읽기 경로**를 바꾼다. 교체 뒤에 옛 인덱스로 들어온 쓰기(변경)가 새 인덱스에 없을 수 있어 [이중 쓰기](#dual-write-pattern)나 재색인 중 변경 반영 계획이 필요하다.
- **임베딩 모델 교체**: 벡터 모델을 바꾸면 차원·공간이 달라 같은 인덱스에 섞을 수 없다. 새 인덱스를 만들고 별칭으로 전환하는 것이 안전하다.

## 그림으로 보기
```mermaid
flowchart LR
  APP["서비스"] --> AL["별칭 production"]
  AL -->|"전환 전"| OLD["옛 인덱스 v1"]
  AL -.->|"원자 교체 후"| NEW["새 인덱스 v2"]
```
```mermaid
sequenceDiagram
  participant B as 배치
  participant ES as 검색 엔진
  participant A as 서비스
  B->>ES: v2 인덱스 생성·채우기
  A->>ES: production 별칭으로 검색(v1)
  B->>ES: POST /_aliases (remove v1, add v2)
  A->>ES: production 별칭으로 검색(v2)
```

## 예시
```json
POST /_aliases
{
  "actions": [
    { "remove": { "index": "docs_v1", "alias": "docs" } },
    { "add":    { "index": "docs_v2", "alias": "docs" } }
  ]
}
```
- 업무 장면: 사내 문서 검색의 임베딩 모델을 바꾸는 날, 새 인덱스를 밤새 구축하고 아침에 별칭만 바꿔 무중단 전환한다. 문제가 생기면 같은 요청으로 v1로 되돌린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 별칭 원자 교체 | 읽기 포인터를 한 번에 바꿈 |
| [이중 쓰기](#dual-write-pattern) | 전환 기간에 두 인덱스에 동시에 씀 |
| [named vectors 마이그레이션](#named-vectors-migration) | 같은 컬렉션 안에 새 벡터 이름을 추가 |
| [블루-그린 재색인](#blue-green-reindex) | 이 방식을 포함한 전체 전략 |

## 더 읽을거리
- [Update aliases API (Elasticsearch)](https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-indices-update-aliases) — 원자 동작·부분 실패 응답(직접 읽음).
- [Collections: aliases (Qdrant)](https://qdrant.tech/documentation/concepts/collections/) — 별칭 교체로 무중단 이전(직접 읽음).
