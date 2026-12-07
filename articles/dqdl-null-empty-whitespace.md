# DQDL NULL·EMPTY·WHITESPACES_ONLY

> DQDL에서 문자열 컬럼의 null, 빈 문자열(""), 공백만 있는 값을 가리키는 특수 키워드(`NULL`, `EMPTY`, `WHITESPACES_ONLY`).

## 쉽게 말하면
설문지에서 "응답 없음"은 세 가지로 나뉜다. 아예 칸이 비어 있음(null), 빈 따옴표만 있음(empty), 스페이스만 눌렀음(whitespaces only). 겉보기엔 다 빈칸이지만 데이터상으론 서로 다른 값이다. 이 키워드들로 각각을 구별해 검사한다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」, 2026-12-07 열람. 실행하지 않음.)
- **NULL / null**: 문자열 컬럼의 null 값에 대해 참. 예: `ColumnValues "colA" != NULL with threshold > 0.5` — null이 아닌 값이 50% 초과이면 참.
- **EMPTY / empty**: 빈 문자열(`""`)에 대해 참. 일부 데이터 형식은 문자열 컬럼의 null을 빈 문자열로 바꾸므로 이를 걸러 내는 데 쓴다.
- **WHITESPACES_ONLY / whitespaces_only**: 공백만 있는 문자열에 대해 참. 예: `ColumnValues "colA" not in ["a", "b", WHITESPACES_ONLY]`.
- **or와 결합**: `(ColumnValues "colA" = NULL) or (ColumnLength "colA" > 5)`, `(ColumnValues "colA" = EMPTY) or (ColumnValues "colA" in ["a","b"])`는 **ROW 방식 평가 옵션이 필요**하다(문서). → [compositeRuleEvaluation.method](#composite-rule-evaluation-method)
- **지원 규칙**: 문서는 이 키워드를 ColumnValues 규칙에서 지원한다고 적는다.
- **숫자·날짜 컬럼의 NULL**: `ColumnValues "colA" in [NULL, "2023-01-01"]`는 값이 2023-01-01이거나 null일 때 참. `(ColumnValues "colA" = NULL) or (ColumnValues "colA" between 1 and 9)`도 ROW 옵션이 필요.
- **실무 팁**(해석): "빈칸"을 완전성으로 센다면 null만 아니라 EMPTY·공백도 결측으로 볼지 정해야 한다. 입력 시스템이 빈 칸을 어떻게 저장하는지 확인하고 세 키워드를 함께 점검한다.
- **문서의 모호한 점**: 숫자·날짜 절의 NULL 설명에 "string column"이라는 문구가 남아 있어 오타로 보인다(문서 표기 이슈, 동작은 확인하지 못함).

## 그림으로 보기
```mermaid
flowchart LR
    V["빈칸처럼 보이는 값"] --> N["NULL"]
    V --> E["EMPTY: 빈 문자열"]
    V --> W["WHITESPACES_ONLY: 공백만"]
```

```mermaid
flowchart TB
    R["or 결합 규칙"] --> O["ROW 방식 옵션 필요"]
```

## 예시
- `ColumnValues "name" not in [EMPTY, WHITESPACES_ONLY]`(키워드를 집합에 넣는 문서 예를 응용) — 빈 이름·공백 이름 거르기. 실행 확인 안 함.
- `ColumnValues "colA" != NULL with threshold > 0.9` — null 비율 10% 미만.

## 헷갈리는 것과 비교
| 값 | 의미 |
|---|---|
| NULL | 값 자체가 없음 |
| EMPTY | 길이 0의 문자열 |
| WHITESPACES_ONLY | 공백 문자만 있는 문자열 |
| 0 / "0" | 값이 있는 것 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Keywords for NULL, EMPTY and WHITESPACES_ONLY
