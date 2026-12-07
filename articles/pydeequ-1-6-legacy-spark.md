# PyDeequ 1.6.0과 구 Spark

> Spark 3.1~3.4에서 쓸 수 있는 PyDeequ의 마지막 릴리스. 이후 버전은 Spark 3.5와 4.1만 지원한다.

## 쉽게 말하면
오래된 컴퓨터 운영체제용 마지막 프로그램 버전과 같다. 새 버전은 새 운영체제만 지원하므로, 오래된 Spark를 쓴다면 마지막으로 지원한 옛 버전(1.6.0)에 머물러야 한다.

## 자세히
(PyDeequ README와 `configs.py` 소스 읽음, 2026-12-07. 설치·실행은 하지 않음.)
- **README**: "PyDeequ 1.7.0+는 Deequ 2.0.21(Spark 3.5)과 Deequ 2.0.18(Spark 4.1)을 따른다. Spark 3.1–3.4는 PyDeequ 1.6.0(이들을 지원하는 마지막 릴리스, Deequ 2.0.8)을 쓰라."
- **소스 주석**: "Deequ 2.0.10+는 spark-3.5와 spark-4.1 빌드만 배포한다. Spark 3.1/3.2/3.3 지원은 상류에서 중단되어 pydeequ는 Spark 3.5와 4.1을 추적한다."
- **정리표**:

| PyDeequ | Deequ | Spark |
|---|---|---|
| 1.6.0 | 2.0.8 | 3.1~3.4 |
| 1.7.0 이상 | 2.0.21 | 3.5 |
| 1.7.0 이상 | 2.0.18 | 4.1 |

- **의미**(해석): Spark 3.4 이하를 계속 쓰면 최신 Deequ 기능과 수정을 못 받는다. 업그레이드가 어렵다면 1.6.0을 고정(pin)하고, 장기적으로 Spark를 3.5 이상으로 올리는 계획을 세운다.
- **고정 설치 예**(일반적 pip 문법, 실행하지 않음): `pip install pydeequ==1.6.0`.
- **함정**: 1.6.0 계열은 `SPARK_VERSION` 매핑이 다를 수 있다. 이 글에서 1.6.0의 소스는 확인하지 않았으므로 해당 버전의 README를 따로 확인한다(해석).
- 이 정보는 README 기준 2026-12-07 시점이며 이후 바뀔 수 있다. → [Spark 버전 맞추기](#spark-version-matching)

## 그림으로 보기
```mermaid
flowchart LR
    S34["Spark 3.1~3.4"] --> P16["PyDeequ 1.6.0 + Deequ 2.0.8"]
    S35["Spark 3.5"] --> P17a["PyDeequ 1.7.0+ + Deequ 2.0.21"]
    S41["Spark 4.1"] --> P17b["PyDeequ 1.7.0+ + Deequ 2.0.18"]
```

```mermaid
flowchart TB
    Q{"Spark 버전?"} -->|3.4 이하| A["1.6.0 고정 + 업그레이드 계획"]
    Q -->|3.5 / 4.1| B["최신 PyDeequ"]
```

## 예시
- 사내 Spark 3.3 클러스터: `pydeequ==1.6.0`로 고정하고 README의 구버전 안내를 따른다.
- 마이그레이션 계획표에 "Spark 3.5로 올리면 PyDeequ 1.7+ 사용 가능"을 항목화.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 1.6.0 | 구 Spark 마지막 릴리스 |
| 1.7.0+ | Spark 3.5·4.1 전용 |
| Deequ 2.0.8 | 1.6.0이 쓰는 Deequ |
| [SPARK_VERSION](#spark-version-env-var) | 1.7.0+에서 import 전에 필요한 환경 변수 |

## 더 읽을거리
- [python-deequ README](https://github.com/awslabs/python-deequ) — 버전 안내 원문
- [python-deequ configs.py](https://github.com/awslabs/python-deequ/blob/master/pydeequ/configs.py) — 지원 중단 주석
