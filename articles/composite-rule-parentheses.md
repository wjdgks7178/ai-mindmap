# 복합 규칙의 괄호 규칙

> DQDL에서 규칙을 `and`·`or`로 묶을 때는 각 규칙을 반드시 괄호로 감싸야 한다는 문법 규칙. 레이블도 복합 규칙 전체에 붙여야 한다.

## 쉽게 말하면
수학에서 괄호 없이 "2+3×4"라고 쓰면 해석이 갈리듯, 규칙을 묶을 때도 "어디까지가 한 규칙인지"를 괄호로 알려 줘야 한다. 괄호가 없으면 DQDL이 문법 오류로 거절한다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」, 2026-12-07 열람. 실행은 하지 않음.)
- **and**: 연결된 규칙이 모두 참일 때만 참. 각 규칙을 괄호로 감싼다. 예: `(IsComplete "id") and (IsUnique "id")`.
- **or**: 하나 이상이 참이면 참. 각 규칙을 괄호로 감싼다. 예: `(RowCount "id" > 100) or (IsPrimaryKey "id")`.
- **연쇄·중첩 허용(문서)**: `(Mean "Star_Rating" > 3) and (Mean "Order_Total" > 500) and (IsComplete "Order_Id")`, 또는 `(Mean "Star_Rating" > 3) and ((Mean "Order_Total" > 500) or (IsComplete "Order_Id"))`, `(RowCount > 0) or ((IsComplete "colA") and (IsUnique "colA"))`.
- **레이블과 괄호**(문서): 레이블은 복합 규칙 **전체**에 적용해야 하므로 전체를 괄호로 감싼 뒤 뒤에 붙인다.
  - 올바른 예: `(isComplete "col" AND RowCount > 0) labels=["foo"="bar"]`
  - 잘못된 예: `(isComplete "colA") AND (RowCount > 0) labels=["foo"="bar"]`(각 규칙만 괄호), `(isComplete "colA" labels=["foo"="bar"]) AND (RowCount > 0)`(규칙 안에 레이블), `isComplete "col" AND RowCount > 0 labels=[...]`(괄호 없음)
- **평가 단위 주의**: 기본 평가는 컬럼 전체로 각 규칙을 먼저 판정한 뒤 합친다. 행 단위로 평가하려면 별도 옵션이 필요하다 → [compositeRuleEvaluation.method](#composite-rule-evaluation-method).
- 괄호 짝이 맞는지는 문서의 중첩 예처럼 안쪽부터 읽으면 확인하기 쉽다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    R1["(규칙 A)"] --> OP["and / or"]
    R2["(규칙 B)"] --> OP
    OP --> C["(복합 규칙) labels=..."]
```

```mermaid
flowchart TB
    G["올바름: (A and B) labels"] --> O["OK"]
    B1["틀림: (A) and (B) labels"] --> X["문법 오류"]
```

## 예시
- `(Completeness "email" > 0.95) and (ColumnLength "email" < 100)` — 두 조건 모두 만족.
- `(RowCount > 0) or ((IsComplete "colA") and (IsUnique "colA"))` — 중첩.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 괄호 규칙 | 각 규칙·복합 전체를 괄호로 구분 |
| 평가 방식(COLUMN/ROW) | 괄호와 무관, 평가 단위 설정 |
| 레이블 | 복합 규칙 전체에만 붙음 |
| SQL의 AND/OR | 괄호 없이도 우선순위로 해석 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Composite rules·Labels
