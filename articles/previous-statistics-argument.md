# previous_statistics 인자

> TFDV `validate_statistics`에 **이전 날짜(또는 이전 배치)의 통계를 `previous_statistics=`로 넘기면**, 현재 학습 데이터와 비교해 *드리프트(drift)*를 검사한다. 비교 기준은 스키마의 `drift_comparator` 임계값이다.

## 쉽게 말하면
체중계를 매일 같은 시간에 재고 "어제보다 3kg 늘었다"를 알려 주는 알림과 같다. `previous_statistics`는 어제의 기록을 건네 주는 칸이고, 칸이 비어 있으면 비교할 어제가 없어 알림도 없다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인, 2026-12-05. 직접 실행은 하지 않았다.)
- **호출 형태(문서)**:
  ```python
  train_day1_stats = tfdv.generate_statistics_from_tfrecord(data_location=train_day1_data_path)
  tfdv.get_feature(schema, 'payment_type').drift_comparator.infinity_norm.threshold = 0.01
  drift_anomalies = tfdv.validate_statistics(
      statistics=train_day2_stats, schema=schema, previous_statistics=train_day1_stats)
  ```
  `statistics`가 *현재(2일차)*, `previous_statistics`가 *이전(1일차)*이다.
- **비교 기준 위치**: 스키마 특성의 `drift_comparator`에 임계값을 둔다. skew와 구조는 같고 이름과 비교 대상만 다르다.
- **임계값 종류**: `infinity_norm`은 범주형만, `jensen_shannon_divergence`는 범주형과 수치형 모두 검출(문서 주석. 문서의 드리프트 예시 주석이 `skew_comparator`라고 쓴 것은 복사 흔적으로 보인다).
- **용도**: 같은 학습 데이터 파이프라인이 날짜별로 만드는 데이터가 갑자기 달라졌는지, 즉 *업스트림 변경이나 수집 오류*를 조기 발견한다.
- **운영 팁(일반 지식)**: 비교 대상이 되는 "직전 통계"를 매번 저장해 두어야 한다. 파이프라인(TFX 등)에서는 이전 실행의 통계 산출물을 자동 연결하기도 한다.
- **한계**: 바로 전날과만 비교하므로 매일 조금씩 쌓이는 변화는 못 잡을 수 있다([점진적 드리프트의 사각지대](#gradual-drift-blind-spot)).

## 그림으로 보기
```mermaid
flowchart LR
  D1["1일차 통계"] -->|"previous_statistics="| V["validate_statistics"]
  D2["2일차 통계"] -->|"statistics="| V
  C["drift_comparator 임계값"] --> V
  V --> A["Anomalies: 드리프트 보고"]
```
```mermaid
flowchart TD
  S["skew: serving_statistics"] --> X["학습 ↔ 서빙"]
  P["drift: previous_statistics"] --> Y["어제 ↔ 오늘"]
```

## 예시
```python
import tensorflow_data_validation as tfdv
schema = tfdv.infer_schema(day1_stats)
tfdv.get_feature(schema, 'payment_type').drift_comparator.infinity_norm.threshold = 0.01
anoms = tfdv.validate_statistics(statistics=day2_stats, schema=schema,
                                 previous_statistics=day1_stats)
tfdv.display_anomalies(anoms)
```

## 헷갈리는 것과 비교
| 인자 | 비교 | 검출 대상 |
|---|---|---|
| `previous_statistics` | 이전 vs 현재 학습 데이터 | 드리프트 |
| [`serving_statistics`](#serving-statistics-argument) | 학습 vs 서빙 | 스큐 |
| 스키마만 | 스키마 vs 통계 | 규칙 위반 |
| [drift comparator](#tfdv-drift-comparator) | 임계값 설정 위치 | |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 드리프트 검출 예제(열어 확인).
