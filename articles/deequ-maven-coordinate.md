# Deequ Maven 좌표

> Deequ jar를 지정하는 `groupId:artifactId:version` 형식의 이름. PyDeequ에서는 `pydeequ.deequ_maven_coord`가 이를 돌려주고, 세션 설정 `spark.jars.packages`에 넣는다.

## 쉽게 말하면
도서관에서 책을 찾을 때 "서가번호-책이름-판본"을 적어 내면 사서가 가져다준다. Maven 좌표가 그 주소 표기다. Spark가 이 좌표를 보고 인터넷(Maven Central)에서 Deequ 파일을 받아 온다.

## 자세히
(PyDeequ README와 `configs.py` 소스를 읽음, Databricks 문서 참고. 실행은 하지 않음.)
- **형식**: `groupId:artifactId:version`. 소스의 실제 값은 `com.amazon.deequ:deequ:2.0.21-spark-3.5`(Spark 3.5), `com.amazon.deequ:deequ:2.0.18-spark-4.1`(Spark 4.1). 버전 뒤에 `-spark-X.Y` 접미사가 붙어 Spark 호환을 나타낸다. 좌표는 [SPARK_VERSION](#spark-version-env-var)에서 정해진다.
- **세션에 지정(README)**:
```python
spark = (SparkSession.builder
    .config("spark.jars.packages", pydeequ.deequ_maven_coord)
    .config("spark.jars.excludes", pydeequ.f2j_maven_coord)
    .getOrCreate())
```
  `spark.jars.packages`는 받을 패키지를, `spark.jars.excludes`는 충돌 의존성을 제외한다. README는 `f2j_maven_coord`를 제외로 함께 지정한다(제외 대상의 이유는 README에 없다).
- **필요 조건**(해석): Spark가 Maven 저장소에 접근해야 jar를 받는다. 폐쇄망이면 jar를 미리 받아 `spark.jars`로 지정하거나 내부 저장소를 쓴다.
- **코드로 설정할 수 없을 때**: README는 Databricks 같은 환경에서는 벤더 문서에서 Maven Central의 jar 설치 방법을 확인하라고 한다. → [관리형 Spark의 jar 설치](#managed-spark-jar-install)
- **로그 확인**(일반적 설명): 세션 시작 시 Ivy가 좌표를 해석하며 jar를 내려받는 로그가 보인다.

## 그림으로 보기
```mermaid
flowchart LR
    C["Maven 좌표<br/>com.amazon.deequ:deequ:2.0.21-spark-3.5"] --> S["spark.jars.packages"] --> D["Maven Central에서 jar 다운로드"] --> J["JVM에 Deequ 로드"]
```

```mermaid
flowchart TB
    G["groupId: com.amazon.deequ"] --> A["artifactId: deequ"] --> V["version: 2.0.21-spark-3.5"]
```

## 예시
- 로컬 PySpark: 위 세션 코드로 시작하면 자동 다운로드.
- 폐쇄망: 내부 Maven 저장소를 가리키거나 jar를 수동 배포(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Maven 좌표 | 라이브러리의 이름표 |
| `spark.jars.packages` | 좌표로 받아 오는 설정 |
| `spark.jars` | 로컬 jar 경로로 지정 |
| pip 패키지 `pydeequ` | 파이썬 래퍼, jar는 별도 |

## 더 읽을거리
- [python-deequ README](https://github.com/awslabs/python-deequ) — 세션 설정 예
- [python-deequ configs.py](https://github.com/awslabs/python-deequ/blob/master/pydeequ/configs.py) — 좌표 매핑
