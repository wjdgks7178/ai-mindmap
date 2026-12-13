# 특징 수명주기 단계

> TFDV 스키마의 각 특징(feature)에는 **수명주기 단계(LifecycleStage)** 를 붙일 수 있다. 단계에 따라 그 특징을 **검증할지 말지**가 정해져, 실험 중·폐기 예정 특징 때문에 불필요한 경고가 쏟아지는 것을 막는다.

## 쉽게 말하면
회사 직원 명부에 "정규직·수습·퇴사 예정"이 있다고 하자. 출근 점검은 정규직·수습에게만 하고 퇴사 예정자에게는 안 한다. 특징에 단계를 붙이면 "이건 아직 실험 단계라 검증하지 말자" 같은 판단을 스키마가 기억한다.

## 자세히
(`tensorflow/metadata`의 `schema.proto`를 직접 읽었다. 일부 단계는 파일에 "Experimental and subject to change"로 표시되어 있다.)
- **단계 목록(proto 주석)**
  - `UNKNOWN_STAGE`: 알 수 없음.
  - `PLANNED`: 계획 단계, 아직 만들어지지 않았을 수 있다.
  - `ALPHA`: 프로토타입, 아직 실험에 안 쓰임.
  - `BETA`: 사용자 대상 실험에 쓰임.
  - `PRODUCTION`: 사용자 트래픽의 상당 부분에 쓰임.
  - `DEPRECATED`: 더 이상 지원하지 않음, 새 모델에 쓰지 말 것.
  - `DEBUG_ONLY`: 디버깅 목적에만 존재.
  - `DISABLED`: 이유와 무관하게 모델에서 제외됨.
  - `VALIDATION_DERIVED`: 일반 특징에서 **통계·검증을 위해 파생된** 특징. 통계에는 있어도 입력 데이터에는 없을 수 있다.
- **어떤 단계가 검증되나(proto 주석)**: **`UNKNOWN_STAGE`, `BETA`, `PRODUCTION`, `VALIDATION_DERIVED`만 실제로 검증**된다. `PLANNED`, `ALPHA`, `DISABLED`, `DEBUG_ONLY`는 `DEPRECATED`처럼 취급된다(검증 제외).
- **자손에도 적용**: 구조체(struct) 특징이 `DEPRECATED`이면 그 자식도 암묵적으로 폐기된 것으로 본다.
- **파생 특징 규칙(proto)**: `validation_derived_source`가 설정된 특징은 비활성 단계(`PLANNED`·`ALPHA`·`DEPRECATED`·`DISABLED`·`DEBUG_ONLY`) 또는 `VALIDATION_DERIVED`여야 한다. 어기면 `DERIVED_FEATURE_BAD_LIFECYCLE` 같은 이상이 날 수 있다.
- **쓰는 법(일반 원칙)**: 신규 특징은 `ALPHA`로 시작해 데이터가 안정되면 `BETA`→`PRODUCTION`으로 올리고, 쓰지 않게 되면 `DEPRECATED`로 바꾼다. 상태 변경 이력은 변경 기록에 남긴다.

## 그림으로 보기
```mermaid
flowchart LR
  P["PLANNED"] --> A["ALPHA"] --> B["BETA"] --> R["PRODUCTION"] --> D["DEPRECATED"]
  P -. 검증 안 함 .-> X["제외"]
  A -. 검증 안 함 .-> X
  D -. 검증 안 함 .-> X
```
```mermaid
flowchart TD
  F["특징의 lifecycle_stage"] --> Q{"UNKNOWN·BETA·PRODUCTION<br/>·VALIDATION_DERIVED?"}
  Q -- 예 --> V["스키마 검증 수행"]
  Q -- 아니오 --> S["DEPRECATED처럼 건너뜀"]
```

## 예시
```python
from tensorflow_metadata.proto.v0 import schema_pb2
f = tfdv.get_feature(schema, "new_signal")
f.lifecycle_stage = schema_pb2.ALPHA   # 실험 중이라 검증 제외
```
- 신규 특징이 안정되기 전까지 `ALPHA`로 두면 "새 열 이상" 경고 없이 데이터를 쌓을 수 있다(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 수명주기 단계 | 특징을 검증할지·쓸지의 상태 |
| [스키마 환경](#schema-environment-not-in) | 학습/서빙 같은 상황별 존재 여부 |
| [TFX 스키마 프로토](#tfx-schema-proto) | 이 필드가 속한 구조 |
| [anomalies 유형](#anomalies-proto-type-list) | 단계 위반이 낳는 이상 |

## 더 읽을거리
- [schema.proto — tensorflow/metadata](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/schema.proto) — LifecycleStage 정의(직접 읽음)
