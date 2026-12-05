# 스키마 presence 최소 비율

> TFDV 스키마의 `presence.min_fraction`은 **특성이 전체 예제 중 최소 몇 %에는 값이 채워져 있어야 하는지** 정하는 설정이다. 이 비율 아래로 떨어지면 "값이 너무 자주 비어 있다"는 이상으로 보고된다.

## 쉽게 말하면
회원 가입 양식에서 "전화번호는 가입자 최소 절반은 적어야 한다"는 품질 기준을 세운 것과 같다. 어느 날 전화번호를 적은 사람이 20%뿐이라면 입력란이 깨졌거나 수집 경로가 바뀐 것은 아닌지 알려 준다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인, 2026-12-05. 코드는 문서에서 옮긴 것이며 직접 실행하지는 않았다.)
- **스키마가 기술하는 것**: 예상되는 특성, 타입, 예제당 값의 개수, **각 특성이 전체 예제에서 얼마나 존재하는지**, 값의 도메인.
- **스키마 조각(문서)**: 필수 문자열 특성 `payment_type`은 `value_count` 최소·최대 1, `presence { min_fraction: 1.0, min_count: 1 }`로 추론된다. 즉 *모든 예제에 있어야* 한다.
- **설정 방법(문서)**: `tfdv.get_feature(schema, 'payment_type').presence.min_fraction = 0.5` — 적어도 50%의 예제에는 채워져야 한다고 완화한다.
- **`infer_schema`의 동작**: 통계에서 보수적인 휴리스틱으로 속성을 추론하며, 문서는 **추론된 스키마를 검토하고 도메인 지식으로 다듬을 것을 강하게 권한다**. 학습 데이터에서 항상 있었던 특성은 `min_fraction: 1.0`으로 잡히기 쉬워, 선택적 필드는 직접 낮춰야 한다.
- **언제 낮추나(일반 지식)**: 선택 입력 필드, 일부 채널에서만 수집되는 값처럼 *원래 비는 것이 정상*인 특성. 반대로 핵심 특성은 높게 유지해 수집 장애를 조기에 잡는다.
- **같이 보는 설정**: `min_count`(절대 개수), `value_count`(예제당 값 개수), 환경(`TRAINING`/`SERVING`)별 특성 제외.

## 그림으로 보기
```mermaid
flowchart LR
  I["infer_schema: min_fraction 1.0 추론"] --> R["사람이 검토"]
  R --> E["선택 필드는 0.5 등으로 완화"]
  E --> V["validate_statistics"]
  V --> A["채워진 비율이 낮으면 이상"]
```
```mermaid
flowchart TD
  F["특성 존재 비율"] --> C{"≥ min_fraction?"}
  C -->|"예"| OK["정상"]
  C -->|"아니오"| AN["이상: 값이 너무 자주 비어 있음"]
```

## 예시
```python
schema = tfdv.infer_schema(train_stats)
# 선택 필드는 절반만 채워져도 정상으로 허용
tfdv.get_feature(schema, 'promo_code').presence.min_fraction = 0.5
# 핵심 필드는 엄격히
tfdv.get_feature(schema, 'user_id').presence.min_fraction = 1.0
anoms = tfdv.validate_statistics(new_stats, schema)
```

## 헷갈리는 것과 비교
| 설정 | 의미 |
|---|---|
| `presence.min_fraction` | 값이 있는 예제의 최소 비율 |
| `presence.min_count` | 값이 있는 예제의 최소 개수 |
| `value_count` | 한 예제 안의 값 개수(최소·최대) |
| [스키마 이상 vs skew](#skew-vs-schema-anomaly) | 규칙 위반과 분포 비교의 차이 |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마 추론과 presence 수정 예(열어 확인).
