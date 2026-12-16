# 슬라이스 시뮬레이션 실습

> 가상 데이터를 만들어 **전체 통계로는 멀쩡한데 특정 조각(슬라이스)에서만 문제**가 생기는 상황을 직접 재현하고, 단일 슬라이스와 교차 슬라이스로 찾아 보는 실습.

## 쉽게 말하면
전교 평균 점수는 괜찮은데 특정 반의 특정 과목만 폭락해 있는 상황을 일부러 만들어 놓고, 평균이 아니라 "반×과목" 표로 쪼개 보면 보이는지 확인하는 연습이다.

## 자세히
- 도구: TFDV는 슬라이싱 함수를 `tfdv.StatsOptions(slice_functions=[...])`로 넘기면 슬라이스마다 통계를 계산하고, 결과의 `DatasetFeatureStatisticsList`에 **슬라이스당 `DatasetFeatureStatistics` 하나**가 들어간다. 기본으로 전체 데이터셋 통계도 함께 계산한다(문서 확인, 열람 2026-12).
- 슬라이서 예(문서): `get_feature_value_slicer(features={'country': None})`(국가별), `features={'country': None, 'state': None}`(국가×주 **교차**), `features={'age': [10, 50, 70]}`(특정 값만).
- **실습 설계(제안)**:
  1. 가상 데이터: 국가 3개 × 기기 2종, 한 칸(예: 국가 B × 모바일)에서만 `price` 결측률을 40%로 설정
  2. 전체 통계에서 결측률 확인 → 눈에 띄지 않음(예: 7%)
  3. 단일 슬라이스(국가별, 기기별) 통계 → 희석돼 약하게 보임
  4. 교차 슬라이스(국가×기기) → 문제 칸이 드러남
  5. 결론 정리: "교차 슬라이스가 문제를 찾지만 칸 수가 늘어난다"([조각 통계 저장 비용](#slice-stats-storage-cost), [최소 표본 하한](#slice-min-sample-floor))
- 코드 뼈대(문서 API 인용):
```python
slice_fn = slicing_util.get_feature_value_slicer(features={'country': None, 'device': None})
stats_options = tfdv.StatsOptions(slice_functions=[slice_fn])
```

## 그림으로 보기
```mermaid
flowchart LR
  D["가상 데이터"] --> A["전체 통계: 문제 안 보임"]
  D --> B["단일 슬라이스: 흐릿"]
  D --> C["교차 슬라이스: 문제 칸 발견"]
```
```mermaid
flowchart TD
  O["국가 B × 모바일"] --> M["결측률 40%"]
```

## 예시
- 결과 보고: 전체 7% → 국가 B 15% → 국가 B×모바일 40%.
- 교육 활용: 엑셀 피벗 테이블로 같은 실습을 해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 슬라이스 시뮬레이션 | 문제 재현·탐색 실습 |
| [교차 피처 슬라이싱](#cross-feature-slicing) | 방법 자체 |
| A/B 테스트 | 실험군 비교 |
| 데이터 샘플링 | 일부 추출 |

## 더 읽을거리
- [Get started with TFDV — slices](https://www.tensorflow.org/tfx/data_validation/get_started) — slice_functions 예.
