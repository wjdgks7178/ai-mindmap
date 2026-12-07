# DQDL 집계 함수

> AWS Glue Data Quality의 동적 규칙에서 `last(k)`로 가져온 과거 값 여러 개를 숫자 하나로 줄이는 함수들: avg, median, max, min, sum, std, abs, index.

## 쉽게 말하면
"오늘 방문자 수가 지난 5일과 비교해 괜찮은가?"를 물을 때, 지난 5일 숫자 다섯 개를 그대로 비교할 수는 없다. 평균(avg)이나 최댓값(max)처럼 하나의 숫자로 요약해야 비교할 수 있다. 이 요약 도구가 집계 함수다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」의 Dynamic rules 절, 2026-12-07 열람. 문서를 읽은 것이며 Glue에서 실행하지는 않았다. 동적 규칙은 AWS Glue ETL에서만 지원되고 Glue Data Catalog 기반에서는 지원되지 않는다.)
- **`last(k)`**: 같은 데이터셋의 직전 지표 k개를 참조한다(k ≥ 1). 인자가 없는 `last()`는 가장 최근 1개. 과거가 k개보다 적으면 있는 것 전부를 돌려준다.
- **집계가 필요한 이유**: `k > 1`이면 여러 값이 나오므로 집계 함수가 있어야 유효한 식이 된다. `RowCount > last(5)`는 현재 행 수를 목록과 비교할 수 없어 **오류**가 난다.
- **지원 함수(문서)**:

| 함수 | 의미 |
|---|---|
| `avg(last(k))` | 평균 |
| `median(...)` | 중앙값 |
| `max(...)`, `min(...)` | 최댓값, 최솟값 |
| `sum(...)` | 합 |
| `std(...)` | 표준편차 |
| `abs(...)` | 절댓값 |
| `index(last(k), i)` | 최근 k개 중 i번째 최신 값. i는 0부터 |

- **index 주의**: `index(last(3), 0)`은 가장 최근, `index(last(3), 3)`은 데이터가 3개뿐이라 4번째를 찾으므로 오류.
- **문서의 예**:
  - `RowCount > avg(last(5))` — 현재 행 수가 최근 5회 평균보다 엄격히 큼
  - `DistinctValuesCount "colA" between min(last(10))-1 and max(last(10))+1`
  - `ColumnCorrelation "colA" "colB" < avg(last(10))`
- **선택 요령**(해석): 이상치에 약하면 평균 대신 median, 허용 범위를 정하려면 min·max 구간(위 예), 변동폭 기준이면 std와 조합. 문서에는 std 조합의 예제가 없으므로 구체 식은 직접 검증해야 한다.
- 대부분의 숫자 조건·임계값을 가진 규칙 유형이 동적 규칙을 지원한다(문서의 "Analyzers and Rules" 표 참고).

## 그림으로 보기
```mermaid
flowchart LR
    H["과거 지표 5개"] --> L["last(5)"] --> A["avg / median / max ..."] --> N["숫자 1개"] --> C["현재 값과 비교"]
```

```mermaid
flowchart TB
    X["RowCount > last(5)"] --> E["오류: 목록과 비교 불가"]
    Y["RowCount > avg(last(5))"] --> OK["유효"]
```

## 예시
- 일일 적재 행 수가 최근 7회 평균보다 줄면 실패: `RowCount > avg(last(7))`(형식은 문서 예를 따른 것).
- 고유값 수가 최근 10회 범위 ±1을 벗어나면 실패(문서 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `last()` | 직전 1개 |
| `last(k)` | 직전 k개, 집계 필요 |
| 고정 임계값 | 사람이 정한 상수 |
| [Deequ 이상 탐지](#deequ-anomaly-check) | Deequ의 이력 비교, 문법이 다름 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — 동적 규칙·집계 함수
