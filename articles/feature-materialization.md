# 특징 materialization

> 배치로 계산된 특징 값(오프라인 저장소)을 서빙이 빠르게 읽을 수 있는 **온라인 저장소**에 옮겨 적재하는 과정. Feast에서는 `materialize`로 부른다.

## 쉽게 말하면
창고(오프라인)에는 모든 물건이 쌓여 있지만 손님이 줄 서 있는 매장(온라인)에서는 창고까지 다녀올 수 없다. 오늘 팔 물건을 미리 매장 선반에 채워 두는 일이 materialization이다. 선반을 언제, 어느 범위까지 채울지가 핵심 운영 포인트다.

## 자세히
- **정의**: Feast 문서(2026-12 열람)에 따르면 materialization은 feature view의 소스에서 온라인 저장소로 특징 데이터를 적재한다.
- **명령(Python SDK 예)**:
  - `store.materialize(start, end)` — 시간 범위를 명시해 적재. 문서의 Airflow 예시는 늦게 도착하는 데이터를 위해 시작 시각을 1시간 겹치게 잡는다.
  - `store.materialize_incremental(end_ts, feature_views=["my_fv_name"])` — 이전 적재 이후 증분만. `feature_views`를 생략하면 전체 feature view가 대상이다.
- **스케줄은 직접**: Feast가 스스로 돌리지 않는다. 소수의 작업이면 cron으로 충분하고 이력은 레지스트리에 저장된다. 규모가 크면 Kubernetes Job·Airflow로 병렬 실행한다. Airflow 워커에는 GCS·S3의 레지스트리 파일 읽기·쓰기 권한이 필요하다.
- **메모리 주의**: 기본 인프로세스 엔진은 적재할 데이터를 모두 메모리에 올린 뒤 쓰므로 대규모에 부적합할 수 있다고 문서가 말한다. `feature_store.yaml`의 `materialization` 아래 `online_write_batch_size`(예시 10000)로 나눠 쓰거나 Snowflake Compute Engine 같은 연산 엔진을 쓴다.
- **materialize vs push**: materialize는 배치 소스에서 끌어오는 방식, Push API는 스트리밍 파이프라인(Spark, Beam)이 온라인·오프라인 저장소에 직접 밀어 넣는 방식이다.
- **신선도와 비용의 균형(일반 설명)**: 적재 주기가 짧을수록 서빙 특징이 신선하지만 비용·부하가 커진다. 신선도 요구(예: 시간 단위)를 정해 주기를 정하고, 적재 실패·지연은 특징 신선도 지표로 감시한다.

## 그림으로 보기
```mermaid
flowchart LR
A["배치 소스 BigQuery 등"] --> B["materialize 작업"]
S["스케줄러 cron·Airflow"] --> B
B --> C["온라인 저장소"]
C --> D["서빙 get_online_features"]
E["스트림 Push API"] --> C
```

## 예시
- 매시간 Airflow가 `materialize(start=직전 구간-1시간, end=현재)`를 실행해 1시간 겹침으로 늦게 온 데이터를 보정. 하루 한 번 도는 느린 특징은 `materialize_incremental`로 별도 스케줄을 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| materialization | 배치 소스 → 온라인 저장소 적재 |
| [feature view 정의](#feature-view-definition) | 무엇을 적재할지 선언 |
| Push API | 스트리밍 값을 직접 저장소에 씀 |
| ETL | 특징을 계산해 오프라인에 만드는 앞 단계 |

## 더 읽을거리
- [Feast: Running Feast in production](https://docs.feast.dev/how-to-guides/running-feast-in-production) — materialize 호출, 스케줄링, 메모리·배치 크기, push 비교
