# facets-overview 파이썬 패키지

> Facets Overview의 **통계 생성부**를 담은 PyPI 패키지다(`pip install facets-overview`). 데이터셋 여러 개의 특성 통계를 protobuf로 만들어 노트북 시각화에 넘긴다. 다만 저장소가 보관(archived)된 상태라 최신 pandas와의 호환 문제가 있었다.

## 쉽게 말하면
Facets는 "여러 데이터셋의 특성별 요약표를 한 화면에 나란히 보여 주는 대시보드"이고, 이 파이썬 패키지는 그 표 *내용을 계산해 주는 계산기*다. 계산기에 데이터를 넣으면 요약본(protobuf)이 나오고, 화면(웹 컴포넌트)이 그걸 그린다.

## 자세히
(출처: GitHub PAIR-code/facets README를 열어 확인, 그리고 이 세션에서 `facets-overview` 1.1.1을 직접 설치해 실행. 환경: Python 3.13, pandas 3.0.5, protobuf 7.36.1. 2026-12-05.)
- **설치(README)**: `pip install facets-overview`. 1.1.0부터 protobuf 3.20.0 이상이 필요하다. 이 세션에서는 protobuf 7.36.1이 설치됐다.
- **README가 알리는 것**: Overview는 하나 이상의 데이터셋을 *특성별*로 보여 주고, 결측이 많거나 분포 차이가 큰 값을 빨갛게 강조한다. 학습·시험, 학습·서빙 스큐 확인에 쓴다. 저장소는 2024-07-27부로 **보관(읽기 전용)** 상태이고 시각화는 Chrome에서만 동작한다고 알려진 이슈가 있다.
- **직접 실행 결과(통계 생성부)**:
  - `GenericFeatureStatisticsGenerator().ProtoFromDataFrames([...])`에 **pandas DataFrame을 그대로 넣으면 실패**했다: `AttributeError: 'Series' object has no attribute 'ravel'`(pandas 3.0.5). 패키지가 `Series.ravel()`에 의존하기 때문으로 보인다(추정).
  - 우회: 열을 NumPy 배열로 바꾼 **dict**(`{"age": float 배열, "city": object 배열}`)를 `table`로 넘기면 동작했다. 결과 예: train age 평균 39.5, test age 평균 47.6, city 상위 값 train A(626)·B(269), test C(388)·B(312).
  - **결측(NaN)이 있는 열**을 넣으면 `ValueError: Value out of range: -98`로 실패했다(NaN 100개 포함 시도). 이 설정에서는 원인을 끝까지 추적하지 않았다.
- **의미**: 오래된 도구는 의존 라이브러리가 바뀌면 조용히 깨진다. 직접 설치·실행으로 확인하지 않으면 "문서대로 된다"고 착각하기 쉽다. 대안으로 [TFDV](#tfdv-skew-comparator)의 통계 시각화(`visualize_statistics`는 내부적으로 Facets Overview를 쓴다고 TFDV 문서 설명)나 직접 만든 비교표를 고려한다.
- **주의**: 위 실패는 이 세션의 버전 조합에서 관찰한 것이다. 다른 pandas 버전에서는 다를 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터셋 여러 개"] --> G["GenericFeatureStatisticsGenerator"]
  G --> P["DatasetFeatureStatisticsList protobuf"]
  P --> V["Facets Overview 웹 컴포넌트"]
  V --> S["특성별 비교 화면 (결측·분포 차이 빨간색)"]
```
```mermaid
flowchart TD
  A["DataFrame 직접 전달"] --> X["pandas 3: ravel 오류"]
  B["numpy dict 전달"] --> OK["동작"]
  C["NaN 포함"] --> Y["ValueError"]
```

## 예시
```python
# pip install facets-overview   (Python 3.13, pandas 3.0.5에서 시험)
import numpy as np
from facets_overview.generic_feature_statistics_generator import GenericFeatureStatisticsGenerator
def as_table(df):   # DataFrame 대신 numpy dict로 우회
    return {c: df[c].to_numpy(dtype=object) if df[c].dtype == object else df[c].to_numpy(dtype=float)
            for c in df.columns}
proto = GenericFeatureStatisticsGenerator().ProtoFromDataFrames(
    [{"name": "train", "table": as_table(train)}, {"name": "test", "table": as_table(test)}])
```

## 헷갈리는 것과 비교
| 도구 | 역할 |
|---|---|
| facets-overview 패키지 | 통계 protobuf 생성 |
| [Facets Overview 화면](#facets-overview) | 통계를 그리는 웹 컴포넌트 |
| [TFDV](#tfdv-skew-comparator) | 통계 생성·스키마 검증·비교(Facets로 시각화) |
| [Great Expectations](#great-expectations) | 기대치 기반 검증 |

## 더 읽을거리
- [PAIR-code/facets (GitHub)](https://github.com/PAIR-code/facets) — 설치, 노트북 표시, 보관 상태(열어 확인).
- 이번 오류 재현은 위 코드를 pandas 3.x 환경에서 직접 실행하면 된다.
