# Airflow·Spark·dbt 계보 연동

> 스케줄러(Airflow)·엔진(Spark)·변환 도구(dbt)가 직접 코드를 고치지 않고도 OpenLineage 이벤트를 자동으로 내보내게 하는 연동 방식. 각 도구마다 연결 방법이 다르다.

## 쉽게 말하면
공장 라인마다 CCTV를 설치하는 방식이 다르다. 어떤 라인은 카메라를 라인에 내장(리스너)하고, 어떤 라인은 감독관 옷에 달고(래퍼 명령), 어떤 라인은 패키지를 꽂으면 된다. 결과는 같다: 중앙 관제(계보 서버)에 영상이 모인다.

## 자세히
OpenLineage·Airflow 공식 문서(2026-12 열람)에서 확인한 방법이다. 세부 설정 키는 버전에 따라 달라지니 해당 버전 문서를 확인한다.
- **Spark(리스너)**: SparkSession 설정에 리스너와 패키지를 지정한다. 퀵스타트의 예시는 `spark.extraListeners=io.openlineage.spark.agent.OpenLineageSparkListener`, `spark.jars.packages=io.openlineage:openlineage-spark:1.55.0`, `spark.openlineage.transport.type=console`(이벤트를 Spark 로그에 출력)이다. 계보 서버로 보내는 URL 설정과 namespace 설정은 해당 페이지에 없었다.
- **dbt(래퍼)**: `pip3 install openlineage-dbt` 후 `OPENLINEAGE_URL`(예: `http://localhost:5000`)과 선택적으로 `OPENLINEAGE_NAMESPACE`를 설정하고 `dbt` 대신 `dbt-ol run`을 실행한다. 기본인 **아티팩트 모드**는 실행이 끝난 뒤 모델·시드·스냅샷·테스트마다 START와 COMPLETE(또는 FAIL) 이벤트를 내고, `catalog.json`이 있으면 스키마·열 단위 계보도 담는다. `--consume-structured-logs`를 붙이는 **구조화 로그 모드**는 실시간으로 dbt 명령 → 노드 → SQL 쿼리의 중첩 계층을 낸다. 요구 사항: 지원 어댑터(BigQuery, Snowflake, Postgres, Databricks, Trino 등), 접근 가능한 백엔드, 아티팩트 파일.
- **Airflow(제공자 패키지)**: `pip install apache-airflow-providers-openlineage`. 이 제공자는 Airflow 2.11.0 이상이 필요하고 `openlineage-python`·`openlineage-integration-common` 1.55.0 이상을 요구한다고 안내한다. 전송 설정은 별도의 Configuration reference와 Emission policy 문서에 있으며 이번에 열람하지 않았다.
- **공통 포인트(일반 정리)**: ① 이벤트 이름 규칙을 통일([계보 이름 규칙](#lineage-naming-conventions)) ② 환경별 namespace 분리 ③ 계보 서버가 죽어도 작업이 실패하지 않게 비동기·실패 허용 설정 ④ 개인정보가 facet(SQL 등)에 들어가지 않도록 점검 ⑤ 서버는 [Marquez](#marquez) 같은 OpenLineage 호환 백엔드.
- **한계**: 자동 연동이 모든 연산을 추적하지는 못한다(커스텀 UDF, 외부 스크립트). 그런 곳은 직접 이벤트를 보내야 한다.

## 그림으로 보기
```mermaid
flowchart TD
A["Airflow 제공자 패키지"] --> L["OpenLineage 이벤트"]
B["Spark 리스너 + 패키지"] --> L
C["dbt-ol 래퍼 + openlineage-dbt"] --> L
L --> S["Marquez 등 호환 백엔드"]
S --> G["통합 계보 그래프"]
```

## 예시
```bash
pip3 install openlineage-dbt
export OPENLINEAGE_URL=http://localhost:5000
export OPENLINEAGE_NAMESPACE=dev
dbt-ol run     # 모델별 START·COMPLETE 이벤트 발행
```

## 헷갈리는 것과 비교
| 도구 | 연동 방식 |
|---|---|
| Spark | 리스너 클래스와 패키지 설정 |
| dbt | `dbt-ol` 래퍼 명령 |
| Airflow | 제공자 패키지(Airflow 2.11.0 이상) |
| 수동 연동 | 클라이언트로 직접 이벤트 전송 |

## 더 읽을거리
- [OpenLineage: Spark quickstart](https://openlineage.io/docs/integrations/spark/quickstart/quickstart_local/) — 리스너·패키지 설정
- [OpenLineage: dbt integration](https://openlineage.io/docs/integrations/dbt/) — `dbt-ol`, 아티팩트·구조화 로그 모드
- [Airflow OpenLineage provider](https://airflow.apache.org/docs/apache-airflow-providers-openlineage/stable/index.html) — 설치와 버전 요건
