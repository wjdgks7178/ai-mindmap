# 계보 이름 규칙

> 서로 다른 도구(Airflow, Spark, dbt 등)가 같은 데이터셋·작업을 같은 이름으로 부르도록, 이름을 "저장소 주소(namespace) + 그 안의 경로(name)" 규칙으로 정하는 약속. 이름이 어긋나면 계보 그래프가 끊긴다.

## 쉽게 말하면
같은 사람을 어떤 장부는 "김철수", 다른 장부는 "Kim C.S."로 적으면 두 장부를 연결할 수 없다. 모두 "주민 번호" 같은 하나의 기준으로 적으면 연결된다. 계보에서도 같은 테이블은 어느 도구가 보내든 같은 이름이어야 한다.

## 자세히
OpenLineage 이름 규칙 문서(2026-12 열람)의 요점이다.
- **데이터셋 이름 = namespace(저장소 주소) + name(저장소 안 경로)**:
  | 저장소 | namespace | name |
  |---|---|---|
  | Postgres | `postgres://{host}:{port}` | `{database}.{schema}.{table}` |
  | BigQuery | `bigquery` | `{project id}.{dataset}.{table}` |
  | S3 | `s3://{bucket}` | `{object key}` |
  | Kafka | `kafka://{bootstrap host}:{port}` | `{topic}` |
  | Snowflake | `snowflake://{organization}-{account}` | `{database}.{schema}.{table}` |
- **Snowflake의 특별 주의**: 옛 계정 로케이터 형식 대신 조직명-계정명 형식을 권장한다. 형식이 다르게 만든 데이터셋은 계보에서 서로 연결되지 않기 때문이다.
- **작업 이름 = 작업 namespace(보통 클라이언트 설정, 스케줄러에서 유래) + 작업 이름**: Airflow 태스크는 `{dag_id}.{task_id}`(예: `orders_etl.count_orders`), Spark는 `{appName}.{command}.{table}`, SQL은 `{schema}.{table}`, Debezium은 `{topic.prefix}.{taskId}`.
- **핵심 원칙**: "작업 이름은 namespace 안에서 유일하다." 각 데이터셋·작업은 하나의 안정적인 식별자로 풀려야 하고, 같은 자원을 가리키는 서로 다른 생산자가 같은 ID를 만들어야 한다. 문서가 물리적 위치 기반이라고 명시하지는 않지만 위 구조는 식별자를 데이터가 실제 있는 곳에 묶는다.
- **실무 팁(일반 정리)**: ① 이름 규칙을 팀 표준 문서로 두고 연동 설정에서 강제 ② 대소문자·슬래시·호스트 별칭 차이를 정규화 ③ 환경(dev/prod)은 namespace로 분리 ④ 같은 테이블이 두 이름으로 보이면 계보 중복 노드로 의심하고 매핑 규칙을 추가.
- **한계**: 규칙이 없는 사내 저장소(파일 서버, 사내 DB)는 팀이 직접 규칙을 정해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
A["Spark 작업: postgres://db:5432 / app.public.taxes"] --> C["하나의 노드"]
B["Airflow 작업: postgres://db:5432 / app.public.taxes"] --> C
D["이름이 다르면: Postgres://DB / taxes"] -.->|"연결 끊김 중복 노드"| C
```

## 예시
- 일일 특징 테이블 `features.daily`를 dbt가 만들고 Spark가 읽는다. 둘 다 namespace `snowflake://acme-prod`, name `ML.FEATURES.DAILY`로 보내야 계보가 이어진다. 한쪽이 옛 로케이터 형식을 쓰면 그래프에 두 개의 별개 노드가 생긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 계보 이름 규칙 | 같은 자원을 같은 ID로 부르는 약속 |
| [OpenLineage RunEvent](#openlineage-run-event) | 그 이름을 담아 보내는 이벤트 |
| 비즈니스 용어집 | 사람이 읽는 개념 이름(기술 식별자와 다름) |
| 서로게이트 키 | DB 행의 인공 키(계보 이름과 무관) |

## 더 읽을거리
- [OpenLineage: Naming](https://openlineage.io/docs/spec/naming/) — 데이터셋·작업 이름 규칙 표
