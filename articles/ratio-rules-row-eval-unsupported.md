# 행 평가 미지원 규칙

> 복합 규칙을 행 단위(ROW)로 평가할 때 쓸 수 없는, 전체 결과가 비율이나 threshold에 의존하는 DQDL 규칙들.

## 쉽게 말하면
"이 반 학생 중 80%가 합격"은 반 전체를 봐야 알 수 있는 숫자다. 한 학생을 놓고는 "80%"를 판정할 수 없다. 비율을 계산하는 규칙은 행 하나씩 평가하는 방식과 맞지 않는다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」, 2026-12-07 열람. 실행하지 않음.)
- **미지원 목록(문서)**:
  - **비율에 의존**: Completeness, DatasetMatch, ReferentialIntegrity, Uniqueness.
  - **threshold에 의존**: ColumnDataType, ColumnValues, CustomSQL — **`with threshold`를 쓴 경우만** 미지원. `with threshold` 없는 형태는 계속 지원된다.
- **이유**(해석): 이 규칙들의 전체 결과는 데이터셋 수준의 비율(예: 값이 채워진 비율)을 임계값과 비교해 정한다. 행 하나의 통과/실패로 환원되지 않는다.
- **같은 문서의 `with threshold` 구문**: `ColumnValues "colA" in ["A", "B"] with threshold > 0.8`처럼 조건에 맞는 값의 비율을 지정한다(ColumnValues, ColumnDataType, CustomSQL에서만).
- **대응**(해석): 행 단위 결합이 꼭 필요하면 비율 규칙을 빼고 행 조건을 직접 쓴다(예: `ColumnValues "colA" > 10`). 비율 검사는 별도 규칙으로 나눠 COLUMN 방식(기본)에서 평가한다.
- 위 판단은 문서 문구에서 도출한 것이며 실행 확인은 하지 않았다. → [compositeRuleEvaluation.method](#composite-rule-evaluation-method)

## 그림으로 보기
```mermaid
flowchart LR
    R["Completeness 0.9 이상"] --> N["데이터셋 비율 필요"] --> X["ROW 평가 불가"]
```

```mermaid
flowchart TB
    S["규칙 분류"] --> A["행 조건: ColumnValues > 10 → ROW 가능"]
    S --> B["비율·threshold: Completeness, with threshold → COLUMN만"]
```

## 예시
- 불가: `(Completeness "colA" > 0.9) or (ColumnLength "colB" > 5)` 를 ROW로 평가.
- 가능: `(ColumnValues "colA" > 10) or (ColumnLength "colB" > 5)` 를 ROW로 평가.

## 헷갈리는 것과 비교
| 규칙 | ROW 지원 |
|---|---|
| Completeness / Uniqueness | 미지원 |
| DatasetMatch / ReferentialIntegrity | 미지원 |
| ColumnValues (threshold 없음) | 지원 |
| ColumnValues ... with threshold | 미지원 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — 미지원 규칙 목록
