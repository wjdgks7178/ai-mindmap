# serving_statistics 인자

> TFDV의 `validate_statistics`에 **서빙(운영) 데이터의 통계를 `serving_statistics=`로 넘기면**, 학습 데이터 통계와 비교해 *학습-서빙 스큐(skew)*를 검사한다. 비교 기준은 스키마의 `skew_comparator`에 적어 둔 임계값이다.

## 쉽게 말하면
학교 시험(학습)에서 본 문제 유형과 실제 현장(서빙)에서 나오는 문제 유형이 다르면 성적이 실제로는 떨어진다. `serving_statistics`는 "현장 문제 통계표"를 검사기에 건네 주는 칸이다. 칸이 비어 있으면 검사기는 비교 자체를 하지 않는다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인, 2026-12-05. 코드는 문서의 예를 정리한 것이며 직접 실행하지는 않았다.)
- **호출 형태**: 
  `skew_anomalies = tfdv.validate_statistics(statistics=train_stats, schema=schema, serving_statistics=serving_stats)`. 첫 인자 `statistics`가 학습 통계(기준), `serving_statistics`가 비교 대상이다.
- **사전 준비**: ① 학습 통계로 `infer_schema`를 만들고 ② 서빙 데이터로 `generate_statistics_from_tfrecord`(또는 `generate_statistics_from_dataframe`)로 통계를 만든 뒤 ③ 스키마의 특성에 skew comparator 임계값을 설정한다.
  `tfdv.get_feature(schema, 'payment_type').skew_comparator.infinity_norm.threshold = 0.01`
- **임계값 종류**: `infinity_norm`(L-infinity 거리)은 **범주형 특성만** 검출한다. 수치형까지 보려면 `jensen_shannon_divergence` 임계값을 설정한다(문서 주석).
- **결과**: `Anomalies` 프로토콜 버퍼. 예: 서빙에서 `Cash` 값이 많아지면 "High L-infinity distance between serving and training" 이상이 나온다.
- **환경(environment) 주의**: 레이블 열 `tips`가 학습엔 있고 서빙엔 없으면 이상으로 잡힌다. 이럴 때는 스키마 환경(`TRAINING`/`SERVING`)을 설정하고 `environment='SERVING'`으로 검증한다.
- **`serving_statistics`를 빼면**: 스큐 비교는 일어나지 않고 스키마 적합성만 검사한다(문서의 두 호출 형태 비교에서 추론).

## 그림으로 보기
```mermaid
flowchart LR
  T["학습 통계 train_stats"] --> V["validate_statistics"]
  S["서빙 통계 serving_stats"] -->|"serving_statistics="| V
  SC["스키마 skew_comparator 임계값"] --> V
  V --> A["Anomalies: 스큐 이상 보고"]
```
```mermaid
flowchart TD
  I["infinity_norm"] --> C["범주형만"]
  J["jensen_shannon_divergence"] --> B["범주형 + 수치형"]
```

## 예시
```python
import tensorflow_data_validation as tfdv
train_stats = tfdv.generate_statistics_from_tfrecord(data_location=train_path)
schema = tfdv.infer_schema(train_stats)
serving_stats = tfdv.generate_statistics_from_tfrecord(data_location=serving_path)
tfdv.get_feature(schema, 'payment_type').skew_comparator.infinity_norm.threshold = 0.01
anoms = tfdv.validate_statistics(statistics=train_stats, schema=schema,
                                 serving_statistics=serving_stats)
tfdv.display_anomalies(anoms)
```

## 헷갈리는 것과 비교
| 인자 | 비교 대상 | 용도 |
|---|---|---|
| `serving_statistics` | 학습 vs 서빙 | 스큐 |
| [`previous_statistics`](#previous-statistics-argument) | 어제 vs 오늘 학습 데이터 | 드리프트 |
| 스키마만 | 스키마 vs 통계 | 타입·도메인 위반 |
| [skew comparator](#tfdv-skew-comparator) | 임계값을 스키마에 적는 설정 | |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스큐·드리프트 검출 예제(열어 확인).
