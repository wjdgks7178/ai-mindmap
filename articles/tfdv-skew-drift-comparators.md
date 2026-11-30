# TFDV 치우침·드리프트 비교기

> TensorFlow Data Validation(TFDV)은 변수별로 **학습 데이터와 서빙 데이터(치우침, skew)**, 또는 **어제와 오늘 학습 데이터(드리프트, drift)** 의 분포를 비교하고, 거리가 임계값을 넘으면 이상(anomaly)으로 알려 주는 도구다. 거리 척도로 L-무한대 노름과 젠슨-섀넌 발산을 쓴다.

## 쉽게 말하면
어제와 오늘의 점심 메뉴 주문 비율을 막대그래프로 겹쳐 놓고 "한 메뉴의 비율이 1%포인트 넘게 바뀌면 알려 줘"라고 알림을 걸어 두는 것이다. 알림 기준(임계값)과 비교 방식을 변수마다 미리 정해 둔다.

## 자세히
(TFDV 공식 문서 "Get started with TensorFlow Data Validation"을 직접 확인. 아래 거리 계산은 직접 만든 가상 분포로 계산했다.)
- **흐름**: ① 통계 계산 `tfdv.generate_statistics_from_tfrecord` ② 스키마 추론 `tfdv.infer_schema(stats)`(문서는 추론된 스키마를 꼭 검토·수정하라고 권한다) ③ `tfdv.validate_statistics(statistics, schema)`로 이상 탐지. 스키마는 기대 변수, 타입, 값 개수, **각 변수의 존재 비율(presence)**, 도메인을 기술하며 비교적 정적이어야 한다.
- **존재 비율 점검**: `tfdv.get_feature(schema, 'payment_type').presence.min_fraction = 0.5`로 "최소 50% 예제에서 채워져야 함"을 지정할 수 있다. 결측률 모니터링의 기본 장치다.
- **치우침(skew)**: 학습 대비 서빙. `skew_comparator.infinity_norm.threshold = 0.01`을 설정하고 `validate_statistics(statistics=train_stats, schema=schema, serving_statistics=serving_stats)`. 문서의 예: 서빙에서 `Cash` 값이 많아지면 "L-infinity 거리 0.0435984가 임계값 0.01을 넘음, 최대 차이 값: Cash"라는 이상이 나온다.
- **드리프트(drift)**: 날짜 간 학습 데이터 비교. `drift_comparator.infinity_norm.threshold = 0.01`과 `previous_statistics`.
- **척도 선택**: L-무한대 노름은 **범주형 변수에서만** 치우침을 탐지한다. `jensen_shannon_divergence` 임계값을 쓰면 **수치형과 범주형 모두** 탐지한다.
- **환경(Environment)**: 학습에는 있고 서빙에는 없는 변수(예: 라벨)는 `not_in_environment`로 제외해야 가짜 이상이 안 난다.
- **슬라이스**: `slicing_util.get_feature_value_slicer(features={'country': None})`처럼 변수 값별로 통계를 낼 수 있어 집단별 결측률 비교에 쓸 수 있다.
- **직접 계산(가상 결제 방식 분포)**: 학습 {카드 60%, 현금 35%, 기타 5%}, 서빙 {55.64%, 39.36%, 5%}이면 L-무한대 거리 0.0436(현금 3.4%p 차이)로 임계값 0.01을 크게 넘는다. 젠슨-섀넌 발산은 0.00152비트로 숫자가 매우 작다. **두 척도의 값 스케일이 달라 임계값을 따로 정해야 한다**는 뜻이다(스케일 해석은 직접 계산 기준).
- 한계: 임계값 0.01은 문서의 예시일 뿐 정답이 아니다. 알림 피로를 피하려면 데이터 크기와 변동성에 맞춰 조정한다([경보 임계값 사전 정의](#alert-threshold-prespecification)).

## 그림으로 보기
```mermaid
flowchart LR
  T["학습 통계"] --> V["validate_statistics"]
  S["서빙 통계"] --> V
  SC["스키마<br/>skew·drift comparator"] --> V
  V --> A["이상 anomalies"]
  A --> I["원인 조사"]
```
```mermaid
flowchart TD
  C["범주형 변수"] --> L["L-infinity 또는 JS"]
  N["수치형 변수"] --> J["JS만 가능"]
```

## 예시
```python
import tensorflow_data_validation as tfdv
schema = tfdv.infer_schema(train_stats)
tfdv.get_feature(schema, "payment_type").skew_comparator.infinity_norm.threshold = 0.01
anomalies = tfdv.validate_statistics(train_stats, schema, serving_statistics=serving_stats)
tfdv.display_anomalies(anomalies)
```
- 결측 여부(입력이 비었는지)를 별도 범주 변수로 만들어 비교하면 결측 패턴 변화도 감시할 수 있다(제안).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 치우침(skew) | 학습 vs 서빙 비교 |
| 드리프트(drift) | 시간에 따른(날짜 간) 비교 |
| L-무한대 노름 | 범주별 확률 차이의 최댓값. 범주형 전용 |
| 젠슨-섀넌 발산 | 전체 분포 차이. 수치형·범주형 모두 |
| [서빙 결측률 모니터링](#serving-missing-rate-monitoring) | 결측률을 시간 순서로 감시하는 응용 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마·skew·drift comparator·슬라이스·환경. 전체를 읽음.
