# NO_DATA_IN_SPAN 이상

> `NO_DATA_IN_SPAN`은 TFDV에서 **해당 스팬(예: 그날)에 예제가 하나도 없을 때** 나오는 이상이다. 분포 비교 이전에 "데이터가 아예 안 들어왔다"는 가장 기본적인 사고를 알린다.

## 쉽게 말하면
시험 채점을 하려는데 답안지 봉투가 비어 있으면, 점수 분포를 비교하기 전에 "오늘 답안지가 안 왔다"가 먼저다. 이 이상은 그 첫 번째 신호다.

## 자세히
(`anomalies.proto`를 직접 읽었다.)
- **정의(proto 주석)**: "No examples in the span." `Type` 열거형에 `NO_DATA_IN_SPAN = 43`으로 정의되어 있다.
- **관련 유형(proto)**: 데이터 양에 관한 이상은 서로 다른 이름으로 나뉜다.
  - `DATASET_LOW_NUM_EXAMPLES`: 데이터셋에 예제가 **충분하지 않음**(스키마의 최소 개수 제약 위반).
  - `DATASET_HIGH_NUM_EXAMPLES`: 데이터셋 예제가 **너무 많음**.
  - `COMPARATOR_LOW_NUM_EXAMPLES` / `COMPARATOR_HIGH_NUM_EXAMPLES`: 대조군(이전·기준) 데이터셋에 비해 예제가 너무 적음/많음.
  - `NO_DATA_IN_SPAN`: 극단적인 경우로, 그 스팬에 **0건**.
- **원인 후보(일반 원칙)**: ① 상류 수집·전송 중단 ② 파티션 경로·날짜 계산 오류로 빈 경로를 읽음 ③ 지연 도착(늦게 오는 데이터가 아직 안 옴) ④ 의도된 휴무일. 조치는 원인에 따라 다르다.
- **운영 팁(일반 원칙)**: 이 이상은 **다른 모든 비교보다 먼저** 확인해야 한다. 빈 스팬을 그대로 분포 비교에 넣으면 의미 없는 거리값이나 오류가 나온다. 파이프라인에서 "빈 스팬이면 이후 검증을 건너뛰고 별도 경보"로 분기한다. 지연 도착이 흔하면 검증 시점을 늦추거나 재검증을 건다.
- **한계**: 이 글은 `NO_DATA_IN_SPAN`이 TFDV 내부에서 정확히 어떤 코드 경로에서 발생하는지는 확인하지 못했다(proto 정의와 주석만 읽음).

## 그림으로 보기
```mermaid
flowchart TD
  S["오늘 스팬 도착"] --> Q{"예제 수 > 0?"}
  Q -- 아니오 --> N["NO_DATA_IN_SPAN<br/>수집·경로 점검"]
  Q -- 예 --> L{"예제 수 충분?"}
  L -- 아니오 --> LOW["DATASET_LOW_NUM_EXAMPLES"]
  L -- 예 --> C["분포 비교 진행"]
```
```mermaid
flowchart LR
  A["수집 중단"] --> X["빈 스팬"]
  B["경로·날짜 오류"] --> X
  C["지연 도착"] --> X
  X --> N["NO_DATA_IN_SPAN"]
```

## 예시
- 매일 새벽 3시에 어제 파티션을 검증하는 작업이 있는데 원천 전송이 4시에 끝난다면, 매일 `NO_DATA_IN_SPAN`이 난다. 검증 시각을 5시로 옮기거나 도착 완료 신호를 기다리게 한다.
- 교육 소재: 빈 데이터로 통계를 만들어 어떤 이상이 나오는지 직접 확인해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `NO_DATA_IN_SPAN` | 그 스팬에 0건 |
| `DATASET_LOW_NUM_EXAMPLES` | 있기는 한데 기준보다 적음 |
| `FEATURE_TYPE_NOT_PRESENT` | 예제는 있는데 특정 특징 값이 없음 |
| [스팬 기반 검증](#span-based-validation) | 이 이상이 나오는 틀 |

## 더 읽을거리
- [anomalies.proto — tensorflow/metadata](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto) — 유형 정의(직접 읽음)
