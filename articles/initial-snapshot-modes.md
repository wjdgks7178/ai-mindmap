# 스냅샷 모드

> 변경 데이터 캡처(CDC)를 처음 켤 때, 이미 있는 데이터를 **한 번 통째로 읽는 초기 스냅샷**과 그 뒤의 **변경 스트리밍**을 어떻게 이을지 정하는 설정이다. Debezium PostgreSQL 커넥터의 `snapshot.mode`가 대표적인 예다.

## 쉽게 말하면
새 가게 장부를 시작할 때 먼저 창고 재고를 한 번 전부 세고(스냅샷), 그 뒤로는 들어오고 나가는 물건만 기록한다(스트리밍). 재고를 세는 동안에도 물건이 오가므로 "세기 시작한 시점 이후의 기록"을 빠짐없이 이어 붙여야 한다. 스냅샷 모드는 "재고를 언제 다시 셀지" 정하는 규칙이다.

## 자세히
(Debezium PostgreSQL 커넥터 공식 문서의 `snapshot.mode` 부분을 직접 읽음. 앞 10만 자만 읽었다.)
- **`initial`(기본값)**: Kafka 오프셋 토픽이 **없을 때만** 데이터베이스 스냅샷을 한다. 이전에 저장된 LSN이 있으면 그 위치부터 스트리밍을 이어 간다.
- **`always`**: 시작할 때마다 항상 스냅샷. 문서는 WAL 세그먼트가 삭제됐거나 **장애 후 새 주 서버가 승격**된 경우에 쓰라고 한다.
- **`initial_only`**: 스냅샷을 하고 **스트리밍 전에 멈춘다**. 스냅샷이 중단됐으면 다시 시작해 끝나면 멈춘다. 1회성 전체 적재에 해당한다.
- **`no_data`**: **스냅샷을 하지 않는다.** 저장된 LSN이 있으면 거기서, 없으면 **복제 슬롯이 만들어진 시점**부터 스트리밍한다. 문서는 관심 있는 데이터가 **모두 WAL에 남아 있을 때만** 쓰라고 한다.
- **`when_needed`**: 시작 후 **필요할 때만** 스냅샷한다. 오프셋이 없거나, 기록된 로그 위치가 서버에 더는 없을 때다.
- **`configuration_based`**: `snapshot.mode.configuration.based` 접두 속성으로 세부를 제어.
- **`custom`**: `io.debezium.spi.snapshot.Snapshotter`를 직접 구현해 `snapshot.mode.custom.name`으로 지정. 스냅샷 뒤 스트리밍 여부는 `shouldStream()`이 정한다.
- **스냅샷과 스트리밍을 잇는 법(문서)**: `initial`·`always`·`when_needed`는 스냅샷을 **시작하는 시점의 WAL 위치를 기록**하고, 스냅샷이 끝나면 그 위치부터 스트리밍을 재개해 **스냅샷 중 일어난 변경을 놓치지 않는다**. 이는 PostgreSQL 논리 디코딩의 **내보낸 스냅샷**과 같은 발상이다([WAL 논리 디코딩](#wal-logical-decoding)).
- **벡터 DB 동기화에 적용(해석)**: 최초 적재는 `initial`(또는 별도 일괄 임베딩 + `no_data`), 장애로 로그 위치를 잃을 수 있으면 `when_needed`나 `always`로 다시 맞춘다. 스냅샷 중에도 변경이 들어오므로 [멱등 upsert](#idempotent-upsert)와 [버전 가드](#version-guarded-upsert)로 중복·순서 역전을 막는다. 임베딩 비용이 크므로 전체 스냅샷을 자주 다시 하는 `always`는 신중히 쓴다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 커넥터
  participant DB as PostgreSQL
  participant T as 대상(벡터 DB)
  C->>DB: WAL 위치 기록 후 스냅샷 시작
  DB-->>C: 기존 행 전체
  C->>T: 초기 적재(upsert)
  C->>DB: 기록한 위치부터 스트리밍
  DB-->>C: 변경 이벤트
  C->>T: 변경 반영
```
```mermaid
flowchart TD
  S["snapshot.mode"] --> A["initial: 오프셋 없을 때만"]
  S --> B["always: 매번"]
  S --> C["initial_only: 스냅샷 후 정지"]
  S --> D["no_data: 스냅샷 없음"]
  S --> E["when_needed: 위치 유실 시"]
```

## 예시
```json
{
  "name": "docs-connector",
  "config": {
    "connector.class": "io.debezium.connector.postgresql.PostgresConnector",
    "snapshot.mode": "initial"
  }
}
```
- 업무 장면: 위키 DB의 문서를 처음 벡터 DB로 옮기며 `initial`로 전체를 적재하고, 이후에는 변경 이벤트만 반영한다. 장애로 WAL이 지워졌다면 `when_needed`가 다시 스냅샷한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스냅샷 모드 | 초기 적재 시점과 빈도를 정함 |
| [WAL 논리 디코딩](#wal-logical-decoding) | 변경 스트림을 만드는 기능(스냅샷 내보내기 포함) |
| [CDC 최소 1회 전달](#cdc-at-least-once-idempotency) | 이어 붙일 때 생기는 중복 처리 |
| [백필](#backfill-vs-live-write-race) | 앱 쪽에서 과거 데이터를 채우는 작업 |

## 더 읽을거리
- [Debezium PostgreSQL 커넥터 문서](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) — `snapshot.mode` 모드 설명(직접 읽음, 앞 10만 자).
- [Logical Decoding (PostgreSQL 문서)](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html) — 내보낸 스냅샷(직접 읽음).
