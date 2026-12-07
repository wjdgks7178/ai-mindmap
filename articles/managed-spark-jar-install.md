# 관리형 Spark의 jar 설치

> Databricks처럼 코드로 Spark 세션을 설정할 수 없는 관리형 환경에서, Deequ 같은 JVM 라이브러리를 세션 설정 대신 클러스터의 라이브러리 기능으로 설치하는 방법.

## 쉽게 말하면
개인 컴퓨터에선 프로그램 안에서 "이 부품을 받아 와"라고 지시할 수 있지만, 회사가 관리하는 서버는 관리자 화면에서 부품을 등록해야 한다. 관리형 Spark가 그런 환경이다.

## 자세히
(PyDeequ README와 Databricks 문서 「Maven 라이브러리 설치」 기준. 실제 클러스터에서 설치해 보지는 않았다.)
- **README의 안내**: 세션을 코드로 설정할 수 없으면(예: Databricks) 벤더 문서에서 Maven Central의 JAR 설치 방법을 확인하라고 한다.
- **Databricks 클러스터에서 Maven 라이브러리 설치(문서)**: ① Library Source에서 **Maven** 선택, ② `groupId:artifactId:version` 좌표를 입력하거나 Maven Central·Spark Packages에서 검색, ③ (선택) 내부 저장소 URL 입력 — 내부 저장소는 `spark.databricks.driver.disableDefaultMavenCentralResolver` 또는 `...disableSparkPackagesResolver`를 true로 설정해야 한다, ④ (선택) **Exclusions**에 충돌 의존성의 `groupId:artifactId`(예: `log4j:log4j`) 입력, ⑤ **Install**.
- **PyDeequ에 대입**(해석): 좌표는 [Deequ Maven 좌표](#deequ-maven-coordinate)의 값(예: `com.amazon.deequ:deequ:2.0.21-spark-3.5`)을 쓰고, 클러스터의 Spark 버전과 접미사가 맞아야 한다. README가 세션 설정에서 제외하는 `f2j` 의존성은 Exclusions 항목으로 비슷하게 제외할 수 있을 것으로 보이나 문서로 확인하지 못했다. 이 부분은 추정이다.
- **권한·주의(문서)**: 표준 접근 모드에서는 컴퓨트에 대한 CAN ATTACH TO와 CAN MANAGE 권한이 필요하고 Maven 좌표를 허용 목록(allowlist)에 추가해야 한다. 설치 순서가 최종 의존성 트리와 로드 순서를 바꿀 수 있어 오래된 의존성과 먼저 로드되면 실패할 수 있다. Databricks Runtime 14.3 LTS 이하는 Apache Ivy 2.4.0, 15.0 이상은 Ivy 2.5.1 이상으로 Maven을 해석한다.
- 이 문서는 노트북 범위(notebook-scoped) 설치의 JVM 제한을 다루지 않았다. 필요하면 최신 문서를 확인한다.
- `SPARK_VERSION`도 여전히 import 전에 설정해야 한다([SPARK_VERSION 환경 변수](#spark-version-env-var)).

## 그림으로 보기
```mermaid
flowchart LR
    A["관리자 화면: 클러스터 라이브러리"] --> M["Maven 선택"] --> C["좌표 입력"] --> I["설치"] --> R["클러스터 재시작 후 사용"]
```

```mermaid
flowchart TB
    L["로컬 PySpark"] --> S["세션 코드로 jar 지정"]
    D["관리형 Spark"] --> U["UI·API로 클러스터 라이브러리 설치"]
```

## 예시
- Databricks: 클러스터 → Libraries → Install new → Maven → 좌표 입력.
- 허용 목록이 있는 조직: 보안팀에 좌표 승인을 먼저 요청.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 클러스터 라이브러리 | 클러스터 전체에 설치, 재사용 |
| 세션 설정 jar | 세션 시작 때 지정 |
| 노트북 범위 설치 | 해당 노트북에만 적용(Python 중심) |
| Exclusions | 충돌 의존성 제외 |

## 더 읽을거리
- [Databricks: Maven 패키지 설치](https://docs.databricks.com/aws/en/libraries/package-repositories) — 단계·권한·Ivy 버전
- [python-deequ README](https://github.com/awslabs/python-deequ) — 관리형 환경 안내 문구
