# 상위 N개 값과 기타 묶기

> 값 종류가 아주 많은 특징(국가·도시·상품 ID)으로 조각(slice)을 나누면 조각 수가 폭증한다. **자주 나오는 상위 N개 값만 조각으로 만들고 나머지는 "기타"로 묶으면** 통계 양과 노이즈를 함께 줄일 수 있다.

## 쉽게 말하면
학교 급식 만족도를 반별로 조사하는데 반이 1,000개라면 결과표가 너무 길다. 큰 반 10개는 따로 보고, 나머지는 "기타 반"으로 묶어 한 줄로 보는 식이다. 작은 반은 학생 수가 적어 점수가 들쭉날쭉하기도 하다.

## 자세히
(TFDV 시작 문서의 "Computing statistics over slices of data" 절을 직접 읽었다. "기타로 묶기"의 구현은 문서에 없고 아래는 문서의 슬라이서를 이용한 설계다.)
- **TFDV 슬라이스(문서)**: 슬라이스 함수는 Arrow `RecordBatch`를 받아 `(slice key, record batch)` 튜플의 시퀀스를 낸다. 슬라이스를 켜면 출력 `DatasetFeatureStatisticsList`에 **슬라이스마다 `DatasetFeatureStatistics`가 하나씩** 들어가며, 기본으로 전체 데이터셋 통계도 함께 계산된다.
- **세 가지 슬라이서(문서 예시)**: `get_feature_value_slicer(features={'country': None})`는 해당 특징의 **모든 고유 값**마다 조각을 만든다. `{'country': None, 'state': None}`은 두 값의 **교차**마다, `{'age': [10, 50, 70]}`은 **지정한 값**에 대해서만 조각을 만든다.
- **상위 N개 + 기타 설계(일반 원칙)**
  1. 사전 집계로 특징의 값별 빈도를 센다.
  2. 상위 N개 값(또는 전체의 일정 비율을 덮는 값)을 고른다.
  3. 위 문서의 "지정한 값" 슬라이서에 그 목록을 넘겨 N개 조각만 만든다. 나머지 전체의 "기타" 통계가 필요하면 별도 슬라이스 함수(값이 N개에 없으면 `OTHER` 키)를 직접 만든다.
- **이유**: 고유 값이 많으면 조각이 많아져 저장·비교 비용이 늘고, 표본이 작은 조각의 통계는 불안정하다([조각별 최소 표본 수](#min-slice-sample-size)). 또한 교차 슬라이스는 조각 수가 값 종류의 곱으로 늘 수 있다(해석).
- **주의**: "기타"로 묶으면 소수 집단의 문제가 가려진다. 공정성 점검이 목적이면 작은 집단을 오히려 따로 봐야 한다(예: 보호 속성). N은 목적(비용 절감 vs 소수 집단 확인)에 따라 정한다.

## 그림으로 보기
```mermaid
flowchart LR
  V["값 1,000종"] --> C["빈도 집계"]
  C --> T["상위 N개: 개별 조각"]
  C --> O["나머지: 기타 조각 1개"]
```
```mermaid
flowchart TD
  X["country × state 교차"] --> Y["조각 수 = 값 종류의 곱"]
  Y --> Z["상위 N개로 제한"]
```

## 예시
```python
from tensorflow_data_validation.utils import slicing_util
top_ages = [10, 50, 70]
slice_fn = slicing_util.get_feature_value_slicer(features={'age': top_ages})
opts = tfdv.StatsOptions(slice_functions=[slice_fn])
```
- 국가 200개 중 상위 20개만 개별 조각으로 두고, 나머지는 "기타"로 묶어 비교 표의 크기를 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [조각 카디널리티 비용](#slice-cardinality-cost) | 조각 수가 늘 때의 비용 문제 |
| 상위 N + 기타 | 조각 수를 제한하는 해법 |
| [조각별 최소 표본 수](#min-slice-sample-size) | 작은 조각을 보고하지 않는 하한 |
| 지정 값 슬라이서 | 문서가 제공하는 값 목록 지정 방식 |

## 더 읽을거리
- [Get started with TFDV — 슬라이스 통계](https://www.tensorflow.org/tfx/data_validation/get_started) — 슬라이서 예시(직접 읽음)
