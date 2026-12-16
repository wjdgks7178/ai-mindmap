# 필수 피처 존재 비율

> 스키마의 `presence`(`min_fraction`, `min_count`)는 **이 피처가 얼마나 많은 예제에 있어야 하는지**를 정한다. 필수 피처가 자꾸 비면 데이터 수집이 깨졌다는 신호다.

## 쉽게 말하면
회원 가입 양식에서 "이메일"은 100% 채워져야 하고 "추천인"은 일부만 채워져도 된다. 피처마다 최소 채움 비율을 적어 두면 갑자기 이메일이 80%만 들어오는 사고를 잡는다.

## 자세히
TFDV *Get started*(열람 2026-12):
- 예: `presence { min_fraction: 1.0 min_count: 1 }` = 모든 예제에 있어야 함.
- **완화 방법**: 피처를 "예제의 50% 이상에서 채워지면 됨"으로 바꾸려면 `tfdv.get_feature(schema, 'payment_type').presence.min_fraction = 0.5`.
- 필수 피처가 지정 비율 미달이면 이상(anomaly)으로 보고된다.
- **정하는 법(제안)**: ① 비즈니스상 반드시 있어야 하는 필드는 1.0 ② 선택 필드는 정상 운영에서의 최저 비율 ± 여유 ③ 결측이 정상인 경우(조건부 필드)는 이유를 스키마 이력에 적는다([스키마 변경 이력](#schema-version-log)).
- 주의: 너무 빡빡하면 오탐, 너무 느슨하면 수집 버그를 놓친다. 운영 데이터로 분포를 본 뒤 조정([존재 비율 완화](#presence-min-fraction)).

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터"] --> P{"채움 비율 ≥ min_fraction?"}
  P -->|예| OK["정상"]
  P -->|아니오| A["이상: 필수 피처 결측"]
```
```mermaid
flowchart TD
  R["필수 1.0"] --- O["선택 0.5 등"]
```

## 예시
- `email`: min_fraction 1.0, `referrer`: 0.3. 어느 날 email 채움이 85%로 떨어지면 수집 파이프라인 점검.
- 교육 활용: 설문 양식 필수/선택 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| presence | 채워진 예제의 비율 |
| [값 개수](#feature-value-count) | 예제 안의 값 수 |
| 결측치 처리 | 비어 있을 때 채우는 방법 |
| [존재 비율 완화](#presence-min-fraction) | min_fraction 조정 |

## 더 읽을거리
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — presence 설정.
