# 피처 값 개수(value_count)

> 스키마에서 **예제 하나에 이 피처가 가질 수 있는 값의 개수(최소·최대)**를 정한 속성. 값이 1개여야 하는 피처에 2개가 들어오면 이상으로 잡는다.

## 쉽게 말하면
설문지의 "성별: 1개만 선택" 문항에 두 개를 체크하면 오류인 것과 같다. 피처마다 "몇 개의 값이 정상인가"를 적어 두면 어긋난 데이터가 걸린다.

## 자세히
TFDV *Get started*(tensorflow.org, 열람 2026-12):
- 스키마는 **예제마다 값이 몇 개**인지(`value_count`)를 포함한 기대를 기술한다. 예: 필수 문자열 피처 `payment_type`은 `value_count { min: 1 max: 1 }`, `presence { min_fraction: 1.0 min_count: 1 }`, 타입 BYTES.
- `tfdv.infer_schema(stats)`는 기본적으로 **필수 피처의 `value_count.min`과 `max`가 같으면 그 모양(shape)을 추론**한다. 끄려면 `infer_feature_shape=False`.
- 추론 스키마는 "보수적 휴리스틱"으로 안정적 속성만 잡으므로 **검토 후 다듬는 것이 권장**된다.
- 쓰임: 고정 길이 입력(예: 임베딩 벡터 128개 값)을 모델이 기대할 때 길이가 어긋난 예제를 막는다.
- 주의: 데이터가 우연히 모두 같은 개수여도 사실은 가변 길이일 수 있으니 도메인 지식으로 확인([가변 길이 피처](#variable-length-feature)).

## 그림으로 보기
```mermaid
flowchart LR
  E["예제"] --> C{"값 개수가 min~max 안?"}
  C -->|예| OK["정상"]
  C -->|아니오| A["이상: 값 개수 위반"]
```
```mermaid
flowchart TD
  S["infer_schema"] -->|"min = max"| F["고정 모양 추론"]
  S -->|"min ≠ max"| V["가변 길이"]
```

## 예시
```
feature { name: "payment_type" value_count { min: 1 max: 1 } presence { min_fraction: 1.0 } }
```
- 이미지 임베딩 피처가 일부 예제에서 127개 값만 있으면 이상으로 보고.
- 교육 활용: "설문 1개 선택" 비유로 스키마 개념 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| value_count | 예제당 값의 개수 |
| presence | 피처가 존재하는 예제 비율 |
| [가변 길이 피처](#variable-length-feature) | 개수가 달라지는 경우 |
| 도메인(domain) | 허용되는 값의 집합 |

## 더 읽을거리
- [Get started with TensorFlow Data Validation](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마 추론·수정 예.
