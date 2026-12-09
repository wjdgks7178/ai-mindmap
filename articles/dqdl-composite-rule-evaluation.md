# DQDL 복합 규칙 평가 방식

> DQDL의 복합 규칙(`and`·`or`)은 기본적으로 **열 전체를 먼저 평가한 뒤 결과를 합치고**, `ROW` 방식으로 바꾸면 **행마다 조건을 합쳐** SQL처럼 평가한다. 같은 규칙이 평가 방식에 따라 정반대 결과를 낸다.

## 쉽게 말하면
시험 합격 기준이 "국어 60점 이상 **또는** 수학 60점 이상"이라고 하자. 반 전체 평균으로 국어 합격 여부, 수학 합격 여부를 각각 본 뒤 합치는 방식(열 방식)과, 학생 한 명씩 두 과목을 보고 합격 여부를 정하는 방식(행 방식)은 결과가 다르다.

## 자세히
(AWS Glue 개발자 가이드 DQDL 문서를 직접 읽었다.)
- **문법**: 각 규칙은 괄호로 감싸 `and`/`or`로 연결한다. 예: `(IsComplete "id") and (IsUnique "id")`, 중첩도 가능 `(RowCount > 0) or ((IsComplete "colA") and (IsUnique "colA"))`.
- **기본(열 방식)**: 각 규칙을 데이터셋 전체에 개별 평가한 뒤 연산자로 합친다. 문서 예시는 `myCol1`이 `[2, 0]`, `myCol2`가 `[1, 3]`일 때 `(ColumnValues "myCol1" > 1) OR (ColumnValues "myCol2" > 2)`가 각각 실패라 전체 `Failed`.
- **행 방식**: 옵션 `compositeRuleEvaluation.method = "ROW"`(Data Catalog UI에서는 Row/Column 설정)를 주면 복합 규칙이 한 행을 평가하는 단일 규칙처럼 동작한다. 같은 예시에서 두 행 모두 `Passed`가 된다(행 1은 myCol1=2>1, 행 2는 myCol2=3>2).
- **지원 제외**: 비율·임계값에 의존하는 규칙은 행 방식에서 지원되지 않는다 — `Completeness`, `DatasetMatch`, `ReferentialIntegrity`, `Uniqueness`, 그리고 `with threshold`가 붙은 `ColumnDataType`·`ColumnValues`·`CustomSQL`.
- **널 허용과의 관계**: `(ColumnValues "colA" = NULL) or ...` 같은 "널이거나 …"는 ROW 옵션이 필요하다([DQDL NULL 처리](#dqdl-null-handling)).
- **라벨 주의**: 복합 규칙에 라벨을 달 땐 전체를 괄호로 감싼 뒤 `labels=[...]`를 붙여야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 열방식["기본: 열 방식"]
    A1["규칙 1을 전체 열에 평가"] --> M1["결과 합치기"]
    A2["규칙 2를 전체 열에 평가"] --> M1
  end
  subgraph 행방식["ROW: 행 방식"]
    B1["행 하나에 규칙 1 or 2"] --> M2["행별 통과·실패"]
  end
```
```mermaid
flowchart TD
  D["myCol1: 2, 0<br/>myCol2: 1, 3"] --> C["열 방식: Failed"]
  D --> R["행 방식: 두 행 Passed"]
```

## 예시
- 연락처 검사: `(ColumnValues "email" matches "...") or (ColumnValues "phone" matches "...")`를 행 방식으로 두면 "이메일이나 전화번호 중 하나는 유효한 행"을 의미한다. 열 방식이면 이메일 열 전체가 유효한지와 전화 열 전체가 유효한지의 or가 된다.
- 교육 소재: 4행짜리 표를 주고 두 방식의 결과를 손으로 계산해 비교하기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 열 방식(기본) | 열 전체 결과를 합침 |
| 행 방식(ROW) | 행마다 합침, SQL과 비슷 |
| [DQDL NULL 처리](#dqdl-null-handling) | 널 허용 or 규칙이 행 방식을 요구 |
| [특성-검사 다대다 대응](#dq-many-to-many-mapping) | 검사 여러 개를 특성으로 묶는 문제 |

## 더 읽을거리
- [AWS Glue DQDL reference](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — 복합 규칙과 ROW 옵션, 지원 제외 규칙(직접 읽음).
