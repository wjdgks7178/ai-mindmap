# SPARK_VERSION 환경 변수

> PyDeequ가 import되는 순간 읽어서, 어떤 Deequ jar(Maven 좌표)를 쓸지 정하는 환경 변수. 값은 `3.5` 또는 `4.1`.

## 쉽게 말하면
식당에서 주문서에 "맵기 단계"를 먼저 적어야 주방이 그 맵기로 요리한다. PyDeequ는 파일을 불러오는 순간 주문서(`SPARK_VERSION`)를 읽는다. 그러니 주문서는 불러오기 전에 써 둬야 한다.

## 자세히
(PyDeequ 소스 `pydeequ/configs.py`와 README, `awslabs/python-deequ` master, 2026-12-07에 **읽음**. 코드를 실행하지는 않았다. 다운로드한 코드를 직접 실행하려던 시도는 보안상 차단되어 소스 읽기로만 확인한다.)
- **읽는 시점**: 모듈이 로드될 때 `SPARK_VERSION = _get_spark_version()`, `DEEQU_MAVEN_COORD = _get_deequ_maven_config()`가 실행된다. 즉 import 시점에 한 번 결정된다. 그래서 README는 "PyDeequ를 import하기 전에 설정하라"고 한다.
- **미설정 시**: `os.environ["SPARK_VERSION"]`이 없으면 `RuntimeError("SPARK_VERSION environment variable is required. Supported values are: …")`를 낸다(소스).
- **파싱**: 정규식으로 `major.minor`만 뽑는다(`3.5.1` → `3.5`). 그래서 전체 버전 문자열을 넣어도 앞 두 자리만 쓴다.
- **매핑(소스)**: `"3.5"` → `com.amazon.deequ:deequ:2.0.21-spark-3.5`, `"4.1"` → `com.amazon.deequ:deequ:2.0.18-spark-4.1`.
- **미지원 값**: 매핑에 없으면 `RuntimeError("Found incompatible Spark version …; Use one of the Supported Spark versions for Deequ: …")`. 소스 주석은 Deequ 2.0.10 이상이 spark-3.5와 spark-4.1 빌드만 배포하며 Spark 3.1~3.3 지원은 상류에서 끝났다고 설명한다. 매핑 조회에 `spark_version[:3]`(앞 세 글자)을 쓰므로 `3.5`, `4.1`만 유효하다(소스에서 읽은 구현 세부).
- **설정 예**(README):
```python
import os
os.environ["SPARK_VERSION"] = "4.1"   # import pydeequ 보다 먼저
import pydeequ
```
- **함정**(해석): 노트북에서 이미 `import pydeequ`를 한 뒤에 변수를 바꿔도 이미 결정된 값이 유지되므로 커널을 재시작해야 한다. 소스의 `lru_cache`와 모듈 수준 변수 설계에서 추론한 것이다.
- 연관: [Spark 버전 맞추기](#spark-version-matching), [Deequ Maven 좌표](#deequ-maven-coordinate).

## 그림으로 보기
```mermaid
flowchart LR
    E["SPARK_VERSION 설정"] --> I["import pydeequ"] --> M["매핑 조회"] --> C["Deequ Maven 좌표 결정"]
```

```mermaid
flowchart TB
    V["값"] --> A["3.5 → deequ 2.0.21-spark-3.5"]
    V --> B["4.1 → deequ 2.0.18-spark-4.1"]
    V --> X["그 외·없음 → RuntimeError"]
```

## 예시
- Spark 3.5.1 클러스터: `os.environ["SPARK_VERSION"] = "3.5"` 후 import.
- Spark 3.3 클러스터라면 이 변수 대신 PyDeequ 1.6.0 계열을 써야 한다(README).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `SPARK_VERSION` | 어떤 Deequ를 쓸지 정하는 환경 변수 |
| `spark.version` | 실제 Spark 런타임 버전 |
| Deequ Maven 좌표 | 이 변수에서 결정되는 결과값 |
| PyDeequ 버전 | pip로 설치한 파이썬 패키지 버전 |

## 더 읽을거리
- [python-deequ configs.py](https://github.com/awslabs/python-deequ/blob/master/pydeequ/configs.py) — 매핑·오류 처리
- [python-deequ README](https://github.com/awslabs/python-deequ) — 버전 선택 안내
