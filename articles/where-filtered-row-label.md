# where로 걸러진 행의 라벨

> DQDL의 `where` 절로 규칙 대상에서 제외된 행이 행 단위 결과에서 어떻게 표시되는지: 기본은 Passed, 옵션으로 SKIPPED.

## 쉽게 말하면
"A반 학생만 시험 점검"이라고 했을 때 B반 학생은 점검 대상이 아니다. 그런데 결과표에서 B반 학생을 "합격"으로 적을지 "대상 아님(건너뜀)"으로 적을지 정해야 한다. 기본은 합격, 옵션으로 건너뜀을 고를 수 있다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Where Clause 절, 2026-12-07 열람. 실행하지 않음. Where 절은 AWS Glue 4.0에서만 지원.)
- **where 구문**: `<DQDL 규칙> where "<유효한 SparkSQL where 조건>"`. 규칙에 threshold가 있으면 where를 threshold 앞에 둔다: `... where "..." with threshold > 0.9`. 유효하지 않은 SparkSQL이면 규칙 평가가 실패하고 `IllegalArgumentException`이 난다.
- **행 단위 결과의 기본**: 행 단위 오류 식별을 켰을 때, where 절로 걸러진 행은 **Passed**로 표시된다.
- **SKIPPED 옵션**: `additionalOptions`에 `"rowLevelConfiguration.filteredRowLabel":"SKIPPED"`를 주면 걸러진 행을 별도로 SKIPPED로 표시한다.
- **문서의 예**: 규칙 `IsComplete att2 where "att1 = 'a'"`.

| id | att1 | att2 | 기본 | SKIPPED 옵션 |
|---|---|---|---|---|
| 1 | a | f | PASSED | PASSED |
| 2 | b | d | PASSED | SKIPPED (att1이 a 아님) |
| 3 | a | null | FAILED | FAILED |
| 4 | a | f | PASSED | PASSED |
| 5 | b | null | PASSED | SKIPPED (att1이 a 아님) |
| 6 | a | f | PASSED | PASSED |

- **의미**(해석): 기본값에서는 5번 행(att2가 null)이 Passed로 보이지만 실제로는 규칙 대상이 아니었다. 감사나 품질 보고서에서 "정말 통과"와 "검사 안 함"을 구분하려면 SKIPPED 옵션이 낫다.
- **조건부 규칙 예(문서)**: `Completeness "colA" > 0.5 where "colB = 10"`, `ColumnValues "colB" in ["A","B"] where "colC is not null" with threshold > 0.9`.

## 그림으로 보기
```mermaid
flowchart LR
    R["규칙 + where 조건"] --> Y["조건 참: 규칙 평가"]
    R --> N["조건 거짓: 대상 아님"]
    N --> D["기본: PASSED"]
    N --> S["옵션: SKIPPED"]
```

```mermaid
flowchart TB
    O["rowLevelConfiguration.filteredRowLabel"] --> V["SKIPPED"]
```

## 예시
- 국가별 규칙: `IsComplete "tax_id" where "country = 'KR'"` — 외국 행은 SKIPPED로 구분해 보고서 오해 방지.
- 결과 집계 시 SKIPPED를 분모에서 제외하면 실제 검사 대상 기준 통과율이 나온다(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PASSED | 통과로 표시(걸러진 행 포함 가능) |
| SKIPPED | where로 걸러져 검사하지 않음 |
| FAILED | 규칙을 어김 |
| [복합 규칙 평가 방식](#composite-rule-evaluation-method) | 복합 규칙 평가 단위 설정, 별개 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Filtering with Where Clause
