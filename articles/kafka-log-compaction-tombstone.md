# Kafka 로그 컴팩션과 tombstone

> Kafka의 **로그 컴팩션**은 같은 키의 옛 메시지를 지우고 **키마다 최신 값 하나만** 남기는 정리 방식이고, **tombstone**은 **값이 null인 메시지**로 "이 키를 삭제하라"는 표시다.

## 쉽게 말하면
주소록에서 사람마다 가장 최근 연락처 한 줄만 남기고 옛 줄은 지우는 정리다. 누가 탈퇴하면 그 사람 줄을 바로 지우지 않고 "탈퇴" 메모(묘비)를 한동안 붙여 둔다. 다른 사람들이 주소록을 베낄 때 탈퇴 메모를 보고 자기 목록에서 지울 수 있도록 하려는 것이다. 메모를 너무 일찍 떼면 늦게 베끼는 사람은 탈퇴한 사람을 계속 갖고 있게 된다.

## 자세히
(Kafka 공식 문서 페이지는 열리지 않아 Aiven 문서와 설정 해설 글을 직접 읽었다. 공식 문서 대조는 하지 못했다.)
- **컴팩션(Aiven 문서 직접 읽음)**: 컴팩션 토픽에서 로그 클리너가 파티션 안의 **메시지 키마다 최신 값만** 남긴다. 쓰려면 정리 정책을 `compact`로 둔다(전체는 `log.cleanup.policy`, 토픽 단위로도 가능). 클리너가 "더러운 비율(dirty ratio)"을 계산해 **기본 임계 50%**를 넘으면 정리한다(Aiven은 `min_cleanable_ratio`라고 부름). `log.cleaner.min.compaction.lag.ms`로 머리 쪽 일부를 일정 시간 정리하지 않게 하고 `max.compaction.lag.ms`로 최대 지연을 정한다(스레드 사정으로 더 길어질 수 있음).
- **tombstone(Aiven·검색 요약)**: **값이 null인 레코드**. 키는 null이면 안 된다. 문자열 "null"은 묘비가 아니라는 지적도 있다(검색 요약, 직접 열지 않음). 컴팩션 토픽에서만 의미가 있다. 정리 때 로그 클리너가 묘비를 제거하며, **더 오래 두려면 `delete.retention.ms`**를 설정한다.
- **`delete.retention.ms`(monedula 해설 직접 읽음)**: 컴팩션이 옛 값을 지운 뒤 **묘비를 얼마나 유지할지**. 기본 **86,400,000ms(1일)**, 브로커 전체 기본 `log.cleaner.delete.retention.ms`도 1일. 시간이 지나면 다음 컴팩션이 묘비를 지워 **키가 흔적 없이 사라진다**. 시계는 **컴팩션 시점부터** 시작하며 컴팩션은 닫힌 세그먼트만 건드리므로 묘비가 설정보다 오래 남기도 한다.
- **가장 큰 위험**: **뒤처진 소비자**. 맨 처음부터 읽기 시작해 그 유지 시간보다 오래 걸리면 **묘비를 놓칠 수** 있고, 그러면 삭제된 키를 자기 상태에 계속 가진다. Aiven은 "소비자는 `delete.retention.ms`가 끝나기 전에 토픽 머리에 도달해야 모든 묘비를 읽는다"고 쓴다. 권고: 소비자가 오프셋 0부터 전체를 읽는 데 걸리는 최대 시간(복구·재구축 포함)보다 길게 설정하고, 상태를 재구축하는 토픽에서는 **0으로 두지 않는다**.
- **벡터 DB 동기화와의 관계(해석)**: DB의 삭제를 CDC로 Kafka에 흘려 보낼 때 삭제는 키 + null 값 메시지가 된다. 벡터 DB 소비자가 오래 멈췄다 돌아오면 묘비가 이미 지워져 **삭제된 문서의 벡터가 계속 남는** 문제가 생길 수 있어 `delete.retention.ms`와 소비자 지연 감시가 필요하다. 주기적인 전체 대조(reconciliation)도 안전장치다. → [Tombstone 삭제](#tombstone-deletion).

## 그림으로 보기
```mermaid
flowchart LR
  A["key=A, v1"] --> C["컴팩션"]
  B["key=A, v2"] --> C
  D["key=A, null 묘비"] --> C
  C --> R["최신 값(또는 묘비)만 남음"]
  R --> T["delete.retention.ms 후 묘비도 제거"]
```
```mermaid
sequenceDiagram
  participant P as 생산자
  participant K as Kafka 토픽
  participant C as 소비자
  P->>K: key=A, 값 null (삭제)
  Note over K: 묘비는 delete.retention.ms 동안 유지
  C->>K: 읽기(기간 안) → 삭제 반영
  Note over C: 기간을 넘겨 늦게 읽으면 묘비를 놓침
```

## 예시
```properties
cleanup.policy=compact
delete.retention.ms=259200000      # 3일: 소비자 최악 복구 시간보다 길게
min.cleanable.dirty.ratio=0.5      # 기본 임계
```
- 업무 장면: 문서 삭제 이벤트를 Kafka로 보내고 벡터 DB 소비자가 구독하는데, 주말 장애로 이틀 멈출 수 있으니 묘비 유지 시간을 3일로 정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Kafka tombstone | 키 + null 값 메시지(컴팩션 토픽의 삭제 표시) |
| [Tombstone 삭제(벡터 DB)](#tombstone-deletion) | 삭제 표시 후 나중에 물리 제거하는 일반 방식 |
| 시간 기반 보존 | 오래된 메시지를 통째로 지움(키 최신값 유지와 다름) |
| [WAL 논리 디코딩](#wal-logical-decoding) | DB 변경을 읽어 Kafka 등으로 보내는 입구 |

## 더 읽을거리
- [Kafka log cleaner 설정 (Aiven 문서)](https://github.com/aiven/aiven-docs/blob/main/docs/products/kafka/howto/configure-log-cleaner.md) — 컴팩션·묘비·소비자 가시성 규칙(직접 읽음).
- [delete.retention.ms (monedula.dev)](https://monedula.dev/kafka/configs/delete-retention-ms/) — 기본값·위험·권고(직접 읽음, 비공식 해설).
