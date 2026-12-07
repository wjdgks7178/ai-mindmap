# DQDL Analyzers 블록

> 규칙(통과/실패 판정) 없이 통계만 계속 수집하는 DQDL의 `Analyzers = [...]` 블록. 쌓인 통계를 이상 탐지와 추세 확인에 쓴다.

## 쉽게 말하면
체온계로 매일 온도만 재서 기록해 두는 것이다. 아직 "몇 도 이상이면 아프다"는 기준을 정하지 못했어도, 기록이 쌓이면 나중에 기준을 만들거나 평소와 다른 날을 찾아낼 수 있다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」의 Analyzers 절, 2026-12-07 열람. Glue에서 실행하지는 않았다. Analyzers는 Glue Data Catalog에서는 지원되지 않는다.)
- **규칙과의 차이(문서 표)**: 둘 다 ruleset의 일부이고 통계와 관찰(observation)을 만든다. 그러나 **조건을 평가·단언할 수 없고**, 실패 시 작업 중단 같은 동작도 설정할 수 없다. 규칙은 이 둘이 가능하다.
- **독립 존재**: 분석기는 규칙 없이 존재할 수 있어 빠르게 설정하고 점진적으로 데이터 품질 규칙을 만들어 갈 수 있다.
- **문서의 예**:
```
Rules = [
   RowCount > avg(last(3))
]
Analyzers = [
   DistinctValuesCount "Name",
   ColumnLength "Name"
]
```
  동적 규칙은 최근 3회 평균 대비 증가를 검사하고, 분석기는 `Name` 컬럼의 고유값 수와 최소·최대 길이를 시간에 따라 기록한다. 결과는 작업 실행의 Data Quality 탭에서 본다.
- **지원 분석기(문서 표 일부)**: RowCount, Completeness, Uniqueness, Mean, Sum, StandardDeviation, Entropy, DistinctValuesCount, Distribution, UniqueValueRatio, ColumnCount, ColumnLength, ColumnValues, ColumnCorrelation, CustomSql, AllStatistics(행·열 수와 컬럼별 완전성·유일성·최솟값·최댓값 등 한꺼번에).
- **Distribution 분석기(문서)**: 수치 컬럼은 동일 폭 구간(bin)의 히스토그램, 문자열·날짜·불리언은 빈도 상위 20개를 내림차순으로 반환한다. NULL은 제외. 첫 실행 때 정한 구간 경계를 이후 실행에서 재사용(frozen edges)해 비교가 가능하며, 값이 경계 밖으로 2% 넘게 몰리면 정보성 관찰, 5% 넘게 3회 연속이면 자동 재구간(rebin)이 일어난다. `rebin = false`로 끌 수 있다.
- **운영 흐름**(해석): 처음엔 Analyzers로 통계만 쌓고 → 추세를 본 뒤 → 동적 규칙·고정 규칙으로 승격.

## 그림으로 보기
```mermaid
flowchart LR
    A["Analyzers 블록"] --> S["통계 수집·기록"] --> T["추세·이상 탐지"] --> R["확신이 서면 규칙으로 승격"]
```

```mermaid
flowchart TB
    Rule["규칙"] --> P["통과/실패 판정 + 중단 설정"]
    An["분석기"] --> O["측정만, 판정 없음"]
```

## 예시
- 새 테이블에 `AllStatistics`를 걸어 두고 2주 뒤 평균·분포를 보고 규칙 기준을 정한다.
- `Distribution "Salary" with bins = 20, rebin = false`(문서의 구문 예)로 구간 고정.

## 헷갈리는 것과 비교
| 개념 | 규칙 | 분석기 |
|---|---|---|
| 통계 생성 | O | O |
| 조건 판정 | O | X |
| 실패 시 작업 중단 | 설정 가능 | 불가 |
| 용도 | 기준 검증 | 기준 탐색·추세 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Analyzers와 Distribution 분석기
