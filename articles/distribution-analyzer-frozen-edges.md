# Distribution 분석기의 고정 경계

> Glue Data Quality의 Distribution 분석기가 첫 실행에서 정한 히스토그램 구간 경계를 이후 실행에서 그대로 재사용하는 동작(frozen edges). 날짜 간 분포 비교를 가능하게 한다.

## 쉽게 말하면
키 재기 눈금자를 매번 다시 만들면 어제와 오늘의 "160~170cm 구간"이 서로 다른 범위가 되어 비교할 수 없다. 첫 날 만든 눈금자를 계속 쓰면 같은 구간끼리 비교된다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Distribution Analyzer 절, 2026-12-07 열람. Glue에서 실행하지는 않았다.)
- **동작(문서)**: 같은 컬럼·같은 구간 수(bins)로 처음 Distribution 분석기를 돌릴 때 컬럼의 현재 값 범위로 구간 경계를 계산하고, 이후 실행에서는 **첫 실행의 경계를 재사용**한다.
- **이유(문서)**: 경계가 고정돼야 시간에 따른 비교가 의미 있다. 고정하지 않으면 데이터 범위가 바뀔 때마다 경계가 이동한다.
- **구간화 방식(문서)**: 숫자 컬럼은 값 범위를 **같은 폭의 구간**으로 나누고 구간별 개수를 센다. 범주형(문자열·날짜·불리언)은 상위 20개 값의 빈도를 내림차순으로 반환. NULL은 제외.
- **출력 형식(문서)**: `DistributionValue` 객체의 `BinEdges`(경계 또는 고유 값), `Count`(빈도), `DataType`.
- **문법 예(문서)**: `Analyzers = [ Distribution "Salary" with bins = 20, rebin = false ]`.
- **단점**(해석): 데이터 범위가 장기적으로 이동하면 경계 밖 값이 첫/마지막 구간에 몰려 해상도가 떨어진다. 그래서 [구간 초과 관찰](#distribution-overflow-observation)과 [자동 재구간화](#auto-rebinning-rule) 기능이 있다.
- **직접 시뮬레이션**: [자동 재구간화](#auto-rebinning-rule)에 첫 날 경계를 고정하고 평균이 매일 3씩 오르는 데이터를 넣은 결과를 실었다.

## 그림으로 보기
```mermaid
flowchart LR
    R1["1일차: 경계 계산"] --> F["경계 고정"] --> R2["2일차 이후: 같은 경계로 분포"] --> C["날짜 간 비교 가능"]
```

```mermaid
flowchart TB
    A["경계 고정 안 함"] --> X["매일 구간 이동 → 비교 불가"]
    B["경계 고정"] --> Y["같은 구간 비교 가능"]
```

## 예시
- `Distribution "Salary" with bins = 20`로 연봉 분포를 매일 기록, 같은 20구간으로 추이 비교.
- 범주형은 상위 20개 값의 비율 변화를 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 고정 경계 | 첫 실행 경계를 재사용 |
| 동적 경계 | 매 실행 새로 계산(비교 어려움) |
| 자동 재구간 | 조건 충족 시 경계 갱신 |
| 분위수 구간 | 개수 균등 분할, 동일 폭과 다름 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Distribution Analyzer
