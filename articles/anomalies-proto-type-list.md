# anomalies.proto 이상 유형 목록

> TFDV가 보고하는 이상(anomaly)은 `anomalies.proto`의 `Type` 열거형에 **약 89개 이름**으로 정의되어 있다. 이름 앞부분(BOOL_·INT_·FEATURE_·COMPARATOR_ 등)만 봐도 "어떤 종류의 문제인지" 짐작할 수 있다.

## 쉽게 말하면
건강검진 결과지에 "혈액", "소변", "시력" 같은 분류와 세부 항목명이 정해져 있는 것과 같다. TFDV도 데이터 검사 결과를 임의의 문장이 아니라 정해진 이름표(타입)로 달아 주어, 사람이 읽기도 쉽고 프로그램이 분기하기도 쉽다.

## 자세히
(`tensorflow/metadata` 저장소의 `anomalies.proto`를 직접 내려받아 열거형을 세었다. 최신 번호는 "Next ID: 89"로 적혀 있다. 일부 항목은 파일에 "experimental and subject to change"로 표시되어 있다.)
- **심각도**: `Severity`는 `UNKNOWN`·`WARNING`·`ERROR` 셋이다. 이상 하나에는 설명(`description`), UI용 짧은 설명(`short_description`), 스키마와 고친 스키마의 차이(`diff_regions`)가 붙는다. 데이터셋 수준 이상은 경로(path)가 없다.
- **분류(이름 접두어 기준, 직접 센 대략치)**
  - `BOOL_TYPE_*`(약 11개), `INT_TYPE_*`(7), `FLOAT_TYPE_*`(8), `ENUM_TYPE_*`(5), `STRING_TYPE_*`: 값의 **타입·범위**가 스키마와 안 맞음. 예: `ENUM_TYPE_UNEXPECTED_STRING_VALUES`, `FLOAT_TYPE_HAS_NAN`, `FLOAT_TYPE_HAS_INF`.
  - `FEATURE_TYPE_*`(약 14): 존재 비율·값 개수·고유값 수 등. 예: `FEATURE_TYPE_NOT_PRESENT`, `FEATURE_TYPE_LOW_FRACTION_PRESENT`, `FEATURE_TYPE_HIGH_UNIQUE`.
  - `SCHEMA_*`: `SCHEMA_MISSING_COLUMN`("열에 대한 통계가 전혀 없음"), `SCHEMA_NEW_COLUMN`("스키마에 없는 새 열"), `SCHEMA_TRAINING_SERVING_SKEW`.
  - `COMPARATOR_*`(7): 두 데이터셋 비교. 예: `COMPARATOR_L_INFTY_HIGH`, `COMPARATOR_JENSEN_SHANNON_DIVERGENCE_HIGH`, `COMPARATOR_NORMALIZED_ABSOLUTE_DIFFERENCE_HIGH`.
  - `DATASET_LOW_NUM_EXAMPLES`·`DATASET_HIGH_NUM_EXAMPLES`, `NO_DATA_IN_SPAN`: 데이터셋 크기·구간.
  - `SPARSE_FEATURE_*`(4), `WEIGHTED_FEATURE_*`(4), `SEQUENCE_VALUE_*`(4): 희소·가중·시퀀스 특징의 구조 오류.
  - 그 밖: `LOW_SUPPORTED_IMAGE_FRACTION`, `EMBEDDING_SHAPE_INVALID`, `MAX_IMAGE_BYTE_SIZE_EXCEEDED`, `NLP_WRONG_LOCATION`, `SEMANTIC_DOMAIN_UPDATE`, `STATS_NOT_AVAILABLE`, `CUSTOM_VALIDATION`, `MULTIPLE_REASONS`.
- **실무에서 보는 법(일반 원칙)**: 결과를 `anomaly_info`에서 읽고 `severity`와 접두어로 분류해 알림 규칙을 만든다. 모든 타입을 외울 필요 없이 자주 걸리는 5~10개부터 익힌다. 목록은 **버전마다 늘어난다.**

## 그림으로 보기
```mermaid
flowchart TD
  A["Anomaly"] --> T["Type 열거형 약 89개"]
  A --> S["Severity: WARNING / ERROR"]
  A --> D["description · diff_regions"]
  T --> T1["타입·범위: BOOL·INT·FLOAT·ENUM"]
  T --> T2["존재·개수: FEATURE_TYPE"]
  T --> T3["스키마: SCHEMA_*"]
  T --> T4["비교: COMPARATOR_*"]
```
```mermaid
flowchart LR
  V["validate_statistics"] --> R["Anomalies 프로토"]
  R --> F{"severity = ERROR?"}
  F -- 예 --> B["파이프라인 중단·알림"]
  F -- 아니오 --> W["경고 기록"]
```

## 예시
```python
anomalies = tfdv.validate_statistics(stats, schema)
for name, info in anomalies.anomaly_info.items():
    print(name, info.severity, info.short_description)
```
- 교육 소재: 일부러 스키마에 없는 열을 넣어 `SCHEMA_NEW_COLUMN`을 만들고, 열 하나를 빼서 `SCHEMA_MISSING_COLUMN`을 만든 뒤 두 이름의 차이를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [새 열 이상](#schema-new-column-anomaly) | 스키마에 없는 열이 들어옴 |
| [누락 열 이상](#schema-missing-column) | 스키마엔 있는데 데이터에 없음 |
| [TFDV 이상 유형](#tfdv-anomaly-types) | 이 목록을 개념으로 설명한 글 |
| Severity | 이상 하나의 심각도(WARNING/ERROR) |

## 더 읽을거리
- [anomalies.proto — tensorflow/metadata](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto) — 유형 정의 원문(직접 읽음)
- [Get started with TensorFlow Data Validation](https://www.tensorflow.org/tfx/data_validation/get_started) — 검증 사용법(직접 읽음)
