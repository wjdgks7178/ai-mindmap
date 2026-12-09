# 구문 검증 규칙

> 데이터 값이 정해진 형식·도메인(허용 값 집합, 범위, 자료형)에 맞는지 정규식과 스키마로 자동 검사하는 규칙. 값이 "현실과 맞는가"는 못 보지만, "형식이 맞는가"는 싸고 빠르게 잡는다.

## 쉽게 말하면
양식 작성 앱이 전화번호 칸에 글자를 쓰면 빨간 줄을 그어 주는 것과 같다. 번호가 진짜 그 사람의 것인지는 모르지만, 적어도 번호 모양이 아닌 입력은 입구에서 막는다.

## 자세히
- **구문적 정확성**: 값이 정의된 형식·도메인에 맞는 정도([정확성의 구문·의미 측면](#data-accuracy-syntactic-semantic)). 의미적 정확성은 별도로 기준 데이터와 대조해야 한다([의미 대조 검사](#semantic-reference-check)).
- **대표 규칙 종류(일반 정리)**: ① 자료형(정수·문자열·날짜) ② 형식(정규식, 예: 코드 `^[A-Z]{3}\d{2}$`) ③ 허용 값 집합(`status ∈ {active, inactive}`) ④ 범위(0~100) ⑤ 널 허용 여부 ⑥ 길이·유일성.
- **도구 예: Pandera(파이썬)**: `DataFrameSchema`에 열별 자료형과 `Check`를 선언한다. 열은 기본적으로 널을 허용하지 않고, `nullable=True`로 허용하며, `coerce=True`면 검사 전에 자료형으로 변환한다. `schema.validate(df, lazy=True)`는 첫 오류에서 멈추지 않고 모든 실패를 모아 `SchemaErrors`로 낸다(문서 2026-12 열람, 아래 예시는 직접 실행해 확인).
- **언제 어디서 돌리나**: 파이프라인 입구(수집 직후), 학습 데이터 생성 직후, 서빙 입력 검증. 실패 행은 폐기·격리·수정 중 정책을 정하고 실패율을 지표로 추적한다. 같은 스키마를 학습과 서빙에 쓰면 [학습-서빙 불일치](#training-serving-skew)도 줄인다.
- **한계**: 형식이 맞는 틀린 값(010-1234-5678이 다른 사람 번호)은 통과한다. 규칙이 너무 엄격하면 정상 데이터를 막고(예: 국제 전화번호), 너무 느슨하면 소용없다.

## 그림으로 보기
```mermaid
flowchart LR
A["들어온 행"] --> B{"자료형·형식·범위·허용값 검사"}
B -->|"통과"| C["다음 단계"]
B -->|"실패"| D["격리 테이블과 실패 사유 기록"]
D --> E["실패율 지표·경보"]
```

## 예시
```python
import pandas as pd
import pandera.pandas as pa

schema = pa.DataFrameSchema({
    "code": pa.Column(str, pa.Check.str_matches(r"^[A-Z]{3}\d{2}$")),
    "status": pa.Column(str, pa.Check.isin(["active", "inactive"])),
    "score": pa.Column(float, pa.Check.in_range(0, 100), nullable=True, coerce=True),
}, strict=True)
df = pd.DataFrame({"code": ["ABC12", "XYZ99", "bad"],
                   "status": ["active", "inactive", "pending"],
                   "score": [10, 55.5, 120]})
schema.validate(df, lazy=True)   # 3건 실패: bad, pending, 120.0
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구문 검증 | 형식·도메인 일치 여부 |
| [의미 대조 검사](#semantic-reference-check) | 값이 현실·기준 데이터와 맞는지 |
| 데이터 드리프트 감지 | 분포 변화(개별 값 검사가 아님) |
| [데이터 불변식 스키마](#data-invariants-schema) | 서빙·학습 입력에 같은 규칙을 적용 |

## 더 읽을거리
- [Pandera: DataFrame Schemas](https://pandera.readthedocs.io/en/stable/dataframe_schemas.html) — 열별 자료형·Check·nullable·coerce·lazy 검증
