# 이상 예제 통계

> `tfdv.validate_examples_in_tfrecord`가 돌려주는, **같은 이상을 가진 예제들끼리 묶어 만든 통계**.

## 쉽게 말하면
불량품이 몇 개인지만 세지 않고, 불량 유형별로 모아 따로 검사하는 상자다.

## 자세히
(TFDV 문서 직접 확인.)
```python
options = tfdv.StatsOptions(schema=schema)
anomalous_example_stats = tfdv.validate_examples_in_tfrecord(
    data_location=input, stats_options=options)
```
- 반환값은 `DatasetFeatureStatisticsList`이며, 각 데이터셋은 **특정 이상을 보이는 예제 집합**이다.
- 용도: 이상이 몇 개 예제에서 나타나는지, 그 예제들의 특성은 무엇인지 파악.
- 집계 수준의 `validate_statistics`가 "요약과 스키마 비교"라면 이쪽은 **예제 하나하나**를 검사한다.

## 그림으로 보기
```mermaid
flowchart LR
  E["예제들"] --> V["예제 단위 검증"]
  V --> G1["이상 A 예제군"]
  V --> G2["이상 B 예제군"]
```

## 예시
도메인 밖 문자열 값이 있는 예제만 모아 어느 소스에서 왔는지 분석.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이상 예제 통계 | 이상별 예제 묶음 |
| validate_statistics | 전체 통계 vs 스키마 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
