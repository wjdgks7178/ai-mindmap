# compositeRuleEvaluation.method

> AWS Glue Data Quality에서 복합 규칙을 컬럼 전체 기준(COLUMN)으로 평가할지 행 단위(ROW)로 평가할지 고르는 옵션.

## 쉽게 말하면
"A 과목 점수가 90 이상이거나 B 과목이 80 이상"이라는 조건을, 학급 전체를 놓고 따질지(반에서 A 과목이 90 이상인 학생이 있는지, B 과목이 80 이상인 학생이 있는지) 학생 한 명씩 따질지(이 학생이 A든 B든 만족하는지) 정하는 설정이다. 결과가 다르다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」, 2026-12-07 열람. 실행하지 않음.)
- **기본(COLUMN 방식)**: 복합 규칙의 각 규칙을 데이터셋 전체에 대해 먼저 판정하고 결과를 합친다.
- **문서의 예**: 데이터 `myCol1`=[2,0], `myCol2`=[1,3]에서 `(ColumnValues "myCol1" > 1) OR (ColumnValues "myCol2" > 2)`. `myCol1 > 1`은 전체로는 실패(0이 있음), `myCol2 > 2`도 실패(1이 있음) → 합쳐서 **Failed**.
- **ROW 방식**: SQL처럼 한 행씩 평가하려면 `additionalOptions`에 `"compositeRuleEvaluation.method":"ROW"`를 지정한다(Scala 예: `JsonOptions("""{"compositeRuleEvaluation.method":"ROW"}""")`). Glue Data Catalog UI에서는 설정 창에서 Row/Column을 고를 수 있다.
- **같은 데이터, ROW 방식 결과(문서)**: 1행(2,1)은 `myCol1 > 1`이 참, 2행(0,3)은 `myCol2 > 2`가 참이므로 두 행 모두 **Passed**. 같은 규칙이 방식에 따라 Failed에서 Passed로 바뀐다.
- **언제 ROW**: NULL·EMPTY 키워드를 or로 결합할 때 필요하다. 문서는 `(ColumnValues "colA" = NULL) or (ColumnLength "colA" > 5)`, `(ColumnValues "colA" = EMPTY) or (ColumnValues "colA" in ["a","b"])` 같은 식에 ROW 옵션이 필요하다고 안내한다.
- **제한**: 비율·threshold에 의존하는 규칙은 ROW에서 지원되지 않는다. → [행 평가 미지원 규칙](#ratio-rules-row-eval-unsupported)
- **판단 기준**(해석): "한 행이 조건을 충족해야 하는가"면 ROW, "데이터셋 전체가 각 조건을 충족해야 하는가"면 COLUMN.

## 그림으로 보기
```mermaid
flowchart LR
    C["복합 규칙"] --> M{"방식"}
    M -->|COLUMN 기본| A["규칙별 전체 평가 후 결합"]
    M -->|ROW| B["행마다 규칙 결합 평가"]
```

```mermaid
flowchart TB
    D["myCol1=[2,0], myCol2=[1,3]"] --> X["COLUMN: Failed"]
    D --> Y["ROW: 모든 행 Passed"]
```

## 예시
- `(ColumnValues "colA" = NULL) or (ColumnLength "colA" > 5)` → ROW 필수.
- 감사 보고용으로 "규칙을 어긴 행 목록"이 필요하면 ROW와 행 단위 결과를 함께 사용(해석).

## 헷갈리는 것과 비교
| 방식 | 평가 단위 | 결과 예(위 데이터) |
|---|---|---|
| COLUMN(기본) | 컬럼 전체 | Failed |
| ROW | 한 행 | Passed(모든 행) |
| [괄호 규칙](#composite-rule-parentheses) | 문법 | 평가 방식과 무관 |
| SQL WHERE | 행 단위 | ROW와 유사 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Composite rules 평가 방식
