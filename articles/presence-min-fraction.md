# 존재 비율 완화

> 스키마의 `presence.min_fraction`을 **정상 운영 수준에 맞게 낮추는** 조정. 실제로는 정상인데 경보가 반복되는 오탐을 줄인다.

## 쉽게 말하면
엘리베이터 정원이 지나치게 엄격하게 6명으로 적혀 있어 매일 경보가 울리면, 실제 안전 기준에 맞게 고쳐야 한다. 단, 너무 올리면 진짜 과적을 놓친다.

## 자세히
- 방법(TFDV 문서 확인): `tfdv.get_feature(schema, 'payment_type').presence.min_fraction = 0.5` — 피처가 예제의 50% 이상에서 채워지면 정상.
- **조정 절차(제안)**: ① 이상 경고가 정상 변동인지 데이터 오류인지 판단 ② 정상 변동이면 최근 N주 운영 데이터의 최저 채움 비율 확인 ③ 그 값에서 여유를 둔 값으로 완화 ④ 변경 사유를 [스키마 변경 이력](#schema-version-log)에 기록 ⑤ 일정 기간 후 재검토.
- **하지 말 것**: 경보가 귀찮다고 0으로 낮추기(검사 무력화). 완화 폭은 근거로 정한다.
- 연결: 오탐이 쌓이면 경보를 무시하게 된다([경보 피로](#alert-fatigue-data)).

## 그림으로 보기
```mermaid
flowchart LR
  F["경고 발생"] --> J{"정상 변동?"}
  J -->|예| T["min_fraction 완화"]
  J -->|아니오| Fx["데이터 수정"]
  T --> L["이력 기록·재검토"]
```
```mermaid
flowchart TD
  X["너무 엄격"] --> FP["오탐↑"]
  Y["너무 느슨"] --> FN["수집 버그 놓침"]
```

## 예시
- `coupon_code` 피처가 프로모션 기간에만 채워져 평소 40% → min_fraction 0.3으로 완화하고 프로모션 캘린더를 비고에 기록.
- 교육 활용: 경보 임계값의 균형 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 존재 비율 완화 | 채움 비율 기준 낮춤 |
| [필수 피처 존재 비율](#required-feature-presence) | 기준 자체 |
| [도메인 확장](#domain-extension) | 허용 값 목록 추가 |
| 경보 끄기 | 검사를 없앰(권장 안 함) |

## 더 읽을거리
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — min_fraction 수정 예.
