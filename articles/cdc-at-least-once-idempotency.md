# CDC 최소 1회 전달과 멱등성

> 변경 데이터 캡처(CDC)는 **같은 변경 이벤트를 두 번 이상 보낼 수 있다(최소 1회, at-least-once).** 받는 쪽은 중복이 와도 결과가 같게 **멱등**하게 처리해야 한다.

## 쉽게 말하면
택배 기사가 "배송 완료" 문자를 보냈는데 전파가 약해서 확인을 못 받았다고 생각해 같은 문자를 한 번 더 보냈다. 받는 사람이 문자를 받을 때마다 택배를 새로 주문하는 구조라면 두 번 주문되지만, "이미 처리한 번호는 무시"하는 구조라면 안전하다. 두 번 와도 같은 결과가 나오는 설계가 멱등성이다.

## 자세히
(Debezium FAQ와 PostgreSQL 커넥터 문서 앞 10만 자, PostgreSQL 논리 디코딩 문서를 직접 읽음. 문서에 쓰이지 않은 처리 요령은 "일반 원칙"으로 표시한다.)
- **정상 vs 장애(Debezium FAQ)**: 정상 운영에서는 소비 애플리케이션이 **모든 이벤트를 정확히 한 번** 보지만, 장애가 나면 **최소 한 번**이다. 커넥터가 죽으면 "이 중복은 항상 하위 소비 애플리케이션에 보인다"고 하며, 위치가 기록되기 전에 죽으면 복구 중 **일부 메시지가 중복**될 수 있다. 네트워크 장애로 쓰기 확인을 못 받아도 반복이 생긴다. 오프셋을 자주 기록하면 반복이 줄지만 성능·처리량이 나빠진다. 토픽 안의 이벤트는 **전체 순서가 있어서** 중복돼도 **모든 이벤트를 적용한 최종 결과는 같다**고 FAQ가 쓴다.
- **중복이 생기는 다른 경우(커넥터 문서)**: **블로킹 스냅샷** 뒤에 스냅샷이 잡은 레코드와 겹치는 이벤트가 나올 수 있고(신호를 보낸 뒤 스냅샷이 시작되기까지의 지연), 스냅샷 중 재시작하면 스냅샷이 다시 시작돼 행이 여러 번 보일 수 있다(문서의 재시작 동작에서 추론). 임시(ad hoc) 스냅샷도 기존 토픽에 덧붙는다.
- **PostgreSQL 쪽 원인(공식 논리 디코딩 문서)**: 슬롯 위치가 **체크포인트에서만 저장**되므로 충돌 뒤 같은 변경이 다시 올 수 있고, 클라이언트는 마지막 LSN을 기록해 중복을 건너뛰거나 복제 기점(origin)을 써서 처리해야 한다([WAL 논리 디코딩](#wal-logical-decoding)).
- **`lsn` 필드**: 각 변경 이벤트의 `source` 블록에 `lsn`(int64, 선택, 예시 24023128)이 있고 문서는 "각 이벤트에 기록된 LSN이 오프셋"이라고 한다.
- **멱등 처리 요령(일반 원칙, 문서에 쓰이지 않음)**: ① 기본키로 **upsert**([멱등 upsert](#idempotent-upsert)) ② 소스별 **처리한 최대 LSN**을 저장하고 그 이하 이벤트는 건너뜀 ③ 삭제도 "이미 없음"을 성공으로 간주 ④ 순서가 뒤바뀔 수 있는 환경은 **버전 가드**([버전 가드 upsert](#version-guarded-upsert)). `lsn`과 `txId`를 함께 쓰면 한 트랜잭션 안의 중복 식별에 도움이 될 수 있다는 것은 추론이다.
- **정확히 한 번(exactly-once)**: Debezium 문서 탐색 메뉴에 별도 페이지가 있으나 이 노드에서는 읽지 않았다. 일반적으로 정확히 한 번은 **최소 한 번 + 멱등 처리**로 실현한다.
- **벡터 DB 연결**: 임베딩은 비싸므로 중복 이벤트마다 다시 임베딩하지 말고 **내용 해시가 같으면 건너뛰는** 단계를 앞에 둔다([청크 내용 해시](#chunk-content-hash)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 소스 DB
  participant K as 커넥터
  participant T as 대상(벡터 DB)
  S->>K: 변경 LSN 100
  K->>T: 이벤트(LSN 100)
  Note over K: 위치 저장 전에 충돌
  K->>T: 재시작 후 이벤트(LSN 100) 다시 전달
  T->>T: 이미 처리한 LSN 100 → 건너뜀(멱등)
```
```mermaid
flowchart TD
  E["이벤트 도착"] --> L{"lsn ≤ 처리한 최대 lsn?"}
  L -->|"예"| X["무시"]
  L -->|"아니오"| H{"내용 해시 같음?"}
  H -->|"예"| Y["임베딩 건너뜀"]
  H -->|"아니오"| Z["임베딩 + upsert, lsn 갱신"]
```

## 예시
```python
last_lsn = load_last_lsn()
def handle(event):
    global last_lsn
    lsn = event["source"]["lsn"]
    if lsn <= last_lsn:
        return                      # 중복
    upsert(event["after"])          # 기본키로 덮어쓰기
    last_lsn = lsn; save_last_lsn(lsn)
```
- 업무 장면: 커넥터가 재시작될 때마다 같은 문서 이벤트가 몇 건씩 다시 와도 검색 인덱스에는 문서가 하나만 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 최소 한 번 | 유실은 없지만 중복 가능 |
| 최대 한 번 | 중복은 없지만 유실 가능 |
| 정확히 한 번 | 결과가 한 번 적용된 것과 같음(보통 멱등 처리로 구현) |
| [멱등 upsert](#idempotent-upsert) | 같은 키로 덮어써 중복 안전 |

## 더 읽을거리
- [Debezium FAQ](https://debezium.io/documentation/faq/) — 정상 vs 장애 시 전달 보장(직접 읽음).
- [Debezium PostgreSQL 커넥터](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) — 스냅샷 중복, `lsn` 필드(직접 읽음, 앞 10만 자).
- [Logical Decoding (PostgreSQL)](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html) — 체크포인트와 중복(직접 읽음).
