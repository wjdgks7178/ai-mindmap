# REPLICA IDENTITY FULL

> PostgreSQL에서 **수정·삭제 이벤트에 "바뀌기 전의 행 전체"를 담게 하는** 설정이다. 기본값은 기본키 열만 담는다. FULL로 두면 삭제 이벤트만 봐도 무엇이 지워졌는지 전체를 알 수 있지만 비용이 든다.

## 쉽게 말하면
택배 반품 접수를 받을 때 "송장 번호"만 적어 두면(기본키), 나중에 그 상자 안에 뭐가 들었는지는 모른다. FULL은 반품 접수 때 **상자 안 물품 목록 전체**를 같이 적어 두는 것이다. 정보는 많아지지만 접수 서류가 무거워진다.

## 자세히
(PostgreSQL 공식 논리 복제 문서와 Debezium PostgreSQL 커넥터 문서를 직접 읽음. Debezium 페이지는 앞 10만 자만 읽었다.)
- **왜 필요한가(공식 문서)**: 게시(publish)되는 표는 **수정·삭제를 복제하려면 replica identity**가 있어야 한다. 구독 쪽이 바꿀 행을 식별해야 하기 때문이다.
- **네 가지 옵션(공식 문서)**: `DEFAULT`(기본키가 있으면 기본키 사용, 없으면 수정·삭제를 복제할 수 없음), `USING INDEX <index>`(고유 인덱스 사용, 인덱스를 지우면 실패), `FULL`(**행 전체가 키**), `NOTHING`(키 없음, 수정·삭제 복제 불가). `NOTHING`이거나 기본키 없는 `DEFAULT`인 표에서 수정·삭제를 하면 게시자에서 **오류**가 난다. `INSERT`는 상관없이 동작한다.
- **이전 행에 무엇이 담기나**: 공식 문서 페이지는 이 부분을 명시하지 않고, 일반 동작은 `DEFAULT`·`USING INDEX`가 키 열, `FULL`이 이전 행 전체, `NOTHING`이 없음이다(문서에 쓰이지 않은 일반 지식). **Debezium 문서(직접 읽음)**가 같은 내용을 확인해 준다: `DEFAULT`에서 UPDATE·DELETE 이벤트는 기본키 열의 이전 값만 담고(수정은 값이 바뀐 기본키 열만), 기본키가 없는 표는 생성(create) 이벤트만 낸다. `FULL`은 **모든 열의 이전 값**, `NOTHING`은 이전 값 정보 없음, `INDEX`는 지정한 인덱스 열의 이전 값. 이벤트의 `before` 필드 사용 가능 여부가 **표별 replica identity 설정에 달려 있다**고 한다.
- **성능 주의(공식 문서)**: FULL이면 구독자가 행을 찾기 위해 **인덱스를 쓸 수 있는 조건**(btree·hash, 부분 인덱스 아님, 맨 앞 필드가 표현식 아닌 열)이 맞아야 하고, 없으면 검색이 **매우 비효율적**일 수 있다. 문서는 다른 방법이 없을 때의 **차선책**으로만 쓰라고 한다. 게시자가 비FULL이면 구독자의 식별 열은 같거나 더 적어야 한다.
- **동기화 설계에서의 의미(해석)**: 벡터 DB 정리에 "삭제 이벤트에 행 전체가 필요하다"면(예: 외래 키 대신 내용으로 청크를 찾아 지울 때) FULL이 유리하지만, 보통은 **기본키(문서 ID)만 있으면 삭제할 수 있도록 ID를 설계**하는 편이 값싸다. 변경 로그가 커지는 비용도 따진다.

## 그림으로 보기
```mermaid
flowchart LR
  U["UPDATE / DELETE"] --> D{"replica identity"}
  D -->|"DEFAULT"| P["이전 값: 기본키 열만"]
  D -->|"FULL"| F["이전 값: 행 전체"]
  D -->|"NOTHING"| N["이전 값 없음 · 수정/삭제 복제 불가"]
```
```mermaid
flowchart TD
  A["기본키 있음"] --> B["DEFAULT로 충분"]
  C["기본키 없음, 고유 인덱스 있음"] --> E["USING INDEX"]
  G["둘 다 없음"] --> H["FULL(차선책) + 구독자 인덱스 확인"]
```

## 예시
```sql
ALTER TABLE orders REPLICA IDENTITY DEFAULT;                       -- 기본키 사용
ALTER TABLE users  REPLICA IDENTITY USING INDEX users_email_key;   -- 고유 인덱스
ALTER TABLE event_log REPLICA IDENTITY FULL;                       -- 행 전체(차선책)
```
- 업무 장면: 기본키가 없는 로그 표를 CDC로 복제하려다 DELETE가 오류가 나서, 임시로 FULL을 걸고 나중에 기본키를 추가하는 개선을 계획한다.

## 헷갈리는 것과 비교
| 설정 | 이전 행에 담기는 것 |
|---|---|
| DEFAULT | 기본키 열 |
| USING INDEX | 지정 인덱스 열 |
| FULL | 모든 열 |
| NOTHING | 없음(수정·삭제 복제 불가) |
- 관련: [WAL 논리 디코딩](#wal-logical-decoding)이 이 설정에 따른 이벤트를 만든다.

## 더 읽을거리
- [Logical Replication — Publication (PostgreSQL 문서)](https://www.postgresql.org/docs/current/logical-replication-publication.html) — replica identity 옵션과 FULL의 주의(직접 읽음).
- [Debezium PostgreSQL 커넥터](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) — 설정별 `before` 필드 내용(직접 읽음, 앞 10만 자).
