# 스키마 검토 체크리스트

> `tfdv.infer_schema`가 만든 스키마는 *초안*이다. 학습 데이터에서 본 것만 규칙으로 굳히므로, 필수 여부·도메인·범위·환경을 사람이 점검해 업무 지식을 반영해야 한다.

## 쉽게 말하면
신입 직원이 지난 한 달 기록을 보고 작성한 "업무 규칙 초안"과 같다. 한 달 동안 한 번도 안 일어난 일은 "일어나면 안 되는 일"로 적혔을 수 있고, 항상 있었던 항목은 "필수"로 적혔을 수 있다. 선배가 훑어보며 고쳐야 쓸모 있는 규칙이 된다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인한 사실에, 일반적인 데이터 검증 실무를 덧붙여 구성한 체크리스트. 2026-12-05. 문서에 이 체크리스트가 그대로 있는 것은 아니며 항목별로 출처를 표시했다.)
- **전제(문서)**: `infer_schema`는 안정적인 속성을 추론하려고 *보수적 휴리스틱*을 쓰고, 문서는 추론된 스키마를 "검토하고 필요하면 다듬어" 도메인 지식을 반영하라고 강하게 권한다. 기본으로 `value_count.min == value_count.max`이면 특성의 모양(shape)을 추론하며 `infer_feature_shape=False`로 끌 수 있다.
- **체크리스트**
  1. **필수 여부(문서: presence)**: 항상 `min_fraction: 1.0`으로 잡힌 특성 중 선택 입력이 있는가 → [presence 완화](#schema-presence-min-fraction).
  2. **도메인(문서)**: 허용 값 목록이 현재 업무와 맞는가. 신규 값 처리 절차가 있는가 → [도메인 갱신](#schema-domain-update).
  3. **값 개수(문서: value_count)**: 한 예제의 값 개수 제약이 실제 의도와 일치하는가(리스트형 특성 등).
  4. **타입**: 숫자가 문자열로 읽히는 등 타입 오추론은 없는가(일반 지식).
  5. **수치 범위(일반 지식)**: 음수가 불가능한 값(나이, 금액)이나 합리적 상·하한이 규칙에 반영됐는가.
  6. **환경(문서)**: 레이블처럼 학습에만 있는 특성은 `TRAINING`/`SERVING` 환경으로 구분했는가. 서빙에서 `tips` 같은 열이 없으면 이상으로 잡힌다.
  7. **비교기(문서)**: skew·drift 임계값이 필요한 특성에 설정됐는가 → [skew vs 스키마 이상](#skew-vs-schema-anomaly).
  8. **버전·승인(일반 지식)**: 스키마를 저장소에 두고 변경 이유를 남기고 있는가.
- **주기**: 데이터 소스가 바뀌거나 이상 경보가 반복될 때, 분기마다 정기 점검(제안).

## 그림으로 보기
```mermaid
flowchart TD
  I["infer_schema 초안"] --> R1["필수 여부"]
  R1 --> R2["도메인"]
  R2 --> R3["값 개수·타입·범위"]
  R3 --> R4["환경 TRAINING/SERVING"]
  R4 --> R5["skew·drift 비교기"]
  R5 --> V["버전 관리·배포"]
```
```mermaid
flowchart LR
  D["초안 스키마"] -->|"사람의 업무 지식"| F["운영용 스키마"]
```

## 예시
```python
schema = tfdv.infer_schema(train_stats)
tfdv.display_schema(schema)                                   # 1) 표로 검토
tfdv.get_feature(schema, 'promo_code').presence.min_fraction = 0.3   # 2) 선택 필드 완화
schema.default_environment.append('TRAINING'); schema.default_environment.append('SERVING')
tfdv.get_feature(schema, 'label').not_in_environment.append('SERVING')  # 3) 레이블 환경
tfdv.write_schema_text(schema, 'schema/schema.pbtxt')          # 4) 버전 관리
```

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 추론된 스키마 | 통계가 만든 초안(보수적 휴리스틱) |
| 운영 스키마 | 검토·수정·버전 관리를 거친 규칙 |
| [스키마는 데이터 계약](#schema-as-contract) | 생산자·소비자 합의 문서로서의 스키마 |
| [TFDV infer_schema](#tfdv-infer-schema) | 초안을 만드는 함수 |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마 추론·수정·환경 설정(열어 확인).
