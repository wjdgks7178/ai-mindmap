# 지정 값 슬라이서

> TFDV에서 **특징의 특정 값만** 지정해 그 값에 해당하는 조각의 통계를 따로 계산하는 슬라이싱 함수.

## 쉽게 말하면
전교생 평균 대신 "10살, 50살, 70살"만 따로 모아 평균을 내 보는 것이다.

## 자세히
(TFDV 문서 직접 확인.)
```python
from tensorflow_data_validation.utils import slicing_util
slice_fn3 = slicing_util.get_feature_value_slicer(features={'age': [10, 50, 70]})
stats_options = tfdv.StatsOptions(slice_functions=[slice_fn3])
```
- 값 목록 대신 `None`을 주면 **모든 고유 값**마다 조각을 만든다. 두 특징을 같이 주면 값 **쌍**(교차) 조각이 된다.
- 슬라이싱을 켜면 출력에 조각별 `DatasetFeatureStatistics`가 여러 개 담기고, 전체 데이터셋 통계도 기본 포함된다.
- 고유 값이 많은 특징에 `None`을 쓰면 조각 수가 폭증한다.

## 그림으로 보기
```mermaid
flowchart TD
  D["데이터"] --> S["슬라이서: age in 10, 50, 70"]
  S --> A["조각 age=10"]
  S --> B["조각 age=50"]
  S --> C["조각 age=70"]
```

## 예시
국가별·국가×주별·특정 연령대별 슬라이서를 한 번에 설정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지정 값 슬라이서 | 고른 값만 |
| 전체 값 슬라이서(None) | 모든 고유 값 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
