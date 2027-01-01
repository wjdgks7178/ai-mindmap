# DQDL 복합 규칙

> AWS Glue Data Quality의 DQDL에서 **여러 규칙을 `and`·`or`로 묶은 규칙**. 각 규칙은 괄호로 감싸야 하며, 기본은 "열 전체로 각 규칙을 먼저 평가한 뒤 결과를 결합"하고, 옵션을 주면 **행 단위**로 결합한다.

## 쉽게 말하면
학교 급식 검사에서 "(위생 점검 통과) **그리고** (온도 기록 있음)"처럼 조건을 이어 붙이는 것이다. 다만 검사 방식이 둘이다. ① 학교 전체에서 각 항목을 따로 검사해 결과를 합치는 방식, ② 학생 한 명(행 하나)마다 두 조건을 같이 보는 방식. DQDL은 기본이 ①이고 ②로 바꿀 수 있다.

## 자세히
(AWS Glue DQDL 참조 문서 기준)
- **문법**: 각 규칙은 **괄호**로 감싼다. 예: `(IsComplete "id") and (IsUnique "id")`, `(RowCount > 100) or (IsPrimaryKey "id")`. 같은 연산자로 여러 규칙을 잇거나 중첩할 수 있다. 예: `(Mean "Star_Rating" > 3) and ((Mean "Order_Total" > 500) or (IsComplete "Order_Id"))`.
- **and**: 묶인 규칙이 모두 참일 때만 참. **or**: 하나 이상이 참이면 참.
- **기본 평가(열/데이터셋 단위)**: 복합 규칙은 **각 규칙을 데이터셋 전체에 대해 먼저 평가**한 뒤 논리 연산으로 결합한다. 문서 예: myCol1=[2,0], myCol2=[1,3]에서 `(ColumnValues "myCol1" > 1) OR (ColumnValues "myCol2" > 2)`는 각각 전체 열 기준으로 실패하므로 결과는 **Failed**.
- **행 단위 평가**: `compositeRuleEvaluation.method`를 `ROW`로 두면 복합 규칙이 **행 하나를 보는 단일 규칙처럼** 동작한다. 같은 예가 행 (2,1)은 myCol1>1이 참이라 Passed, 행 (0,3)은 myCol2>2가 참이라 Passed가 된다. Glue Data Catalog UI에서는 규칙 평가 설정에서 Row 또는 Column을 고른다.
- **행 단위에서 지원되지 않는 규칙**: 비율에 의존하는 Completeness, DatasetMatch, ReferentialIntegrity, Uniqueness는 쓸 수 없다. `with threshold`가 붙은 ColumnDataType, ColumnValues, CustomSQL도 안 된다(임계값 없는 형태는 가능).
- **NULL·EMPTY 키워드와 함께**: `(ColumnValues "colA" = NULL) or (ColumnLength "colA" > 5)`처럼 null이거나 길이가 5 초과인 행을 찾는 규칙은 **ROW 옵션이 필요**하다고 문서가 명시한다.
- **라벨 적용**: 복합 규칙 전체에 라벨을 붙이려면 바깥을 괄호로 감싸야 한다. 예: `((IsComplete "col") AND (RowCount > 0)) labels=["foo"="bar"]`. 괄호 없이 쓰면 잘못된 문법이다.
- **연결**: 동적 규칙(`last()`)과 같이 쓰는 방법은 [동적 규칙](#dynamic-rules-last) 참고(문서상 동적 규칙은 AWS Glue ETL에서만 지원).

## 그림으로 보기
```mermaid
flowchart LR
    A["규칙 A: myCol1 > 1"] --> C["or / and"]
    B["규칙 B: myCol2 > 2"] --> C
    C --> R["복합 규칙 결과"]
```

```mermaid
flowchart TB
    D["기본: 열 단위"] --> D1["각 규칙을 전체 데이터에 평가"] --> D2["결과 결합 → Failed"]
    Rw["ROW 옵션: 행 단위"] --> R1["행마다 두 규칙을 결합"] --> R2["각 행 Passed"]
```

## 예시
```
Rules = [
    (IsComplete "id") and (IsUnique "id"),
    (RowCount > 0) or ((IsComplete "colA") and (IsUnique "colA"))
]
```
- 행 단위: 나이가 26 이상이거나 이름 길이가 4 이상인 행만 통과하는 규칙 `(ColumnValues "age" >= 26) OR (ColumnLength "name" >= 4)` + `"compositeRuleEvaluation.method":"ROW"`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 복합 규칙(기본) | 열 전체 평가 후 결합 |
| 복합 규칙(ROW) | 행마다 결합 |
| 임계값 규칙 | 일정 비율 이상이면 통과 |
| 동적 규칙 | 과거 실행값과 비교 |

## 더 읽을거리
- [AWS Glue DQDL 참조](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — 복합 규칙·행 단위 평가·라벨(직접 읽음)
