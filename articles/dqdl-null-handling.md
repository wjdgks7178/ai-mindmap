# DQDL NULL 처리

> AWS Glue Data Quality의 규칙 언어 DQDL에서 NULL(빈 값) 행은 기본적으로 `ColumnValues` 규칙을 **실패**시키며, `NULL`·`EMPTY`·`WHITESPACES_ONLY` 키워드와 복합 규칙으로 "빈 값은 허용" 같은 의도를 표현한다.

## 쉽게 말하면
출석부에서 "점수는 60점 이상"이라는 규칙을 만들었는데 결석해서 점수 칸이 빈 학생이 있다. 빈 칸을 불합격으로 칠지, 검사 대상에서 뺄지, "빈 칸이거나 60점 이상이면 합격"으로 쓸지 규칙에 분명히 적어야 한다.

## 자세히
(AWS Glue 개발자 가이드의 DQDL 참조 문서를 직접 열어 읽었다. 문서 날짜는 확인하지 못했고 Glue 4.0 기준 기능이 섞여 있다.)
- **키워드 3종**: `NULL`(널 값), `EMPTY`(빈 문자열 `""`), `WHITESPACES_ONLY`(공백만 있는 문자열). 일부 데이터 형식은 문자열 열의 NULL을 빈 문자열로 바꾸기 때문에 EMPTY가 필요하다. 지원 규칙은 `ColumnValues`.
- **허용 비율로 표현**: `ColumnValues "colA" != NULL with threshold > 0.5`는 널이 아닌 값이 50%를 넘으면 통과.
- **숫자·날짜 열**: `ColumnValues "colA" in [NULL, "2023-01-01"]`처럼 집합에 NULL을 넣어 "널 또는 이 날짜"를 허용.
- **복합 규칙으로 허용하기**: `(ColumnValues "colA" = NULL) or (ColumnLength "colA" > 5)`는 "널이거나 길이 5 초과인 행"인데, 문서는 이것이 `compositeRuleEvaluation.method = ROW` 옵션을 요구한다고 밝힌다([복합 규칙 평가 방식](#dqdl-composite-rule-evaluation) 참조).
- **where 절과의 관계**: `IsComplete att2 where "att1 = 'a'"`처럼 조건 행만 검사할 수 있다. 필터로 빠진 행은 기본 `PASSED`로 표시되고, `rowLevelConfiguration.filteredRowLabel = SKIPPED`를 주면 `SKIPPED`로 구분된다.
- **주의(일반 원칙)**: "널 허용"과 "널 불허"를 규칙마다 일부러 정하지 않으면 도구의 기본 동작이 정책이 된다. 규칙 문서에 한 줄로 적어 두자.

## 그림으로 보기
```mermaid
flowchart TD
  V["열 값"] --> N{"NULL인가?"}
  N -->|"예"| R1{"규칙에 NULL 허용 표기?"}
  R1 -->|"예"| P["통과"]
  R1 -->|"아니오"| F["실패"]
  N -->|"아니오"| C["일반 조건 검사"]
```
```mermaid
flowchart LR
  K["NULL"] --- E["EMPTY"] --- W["WHITESPACES_ONLY"]
```

## 예시
- 선택 입력 열 `memo`: `ColumnValues "memo" in [NULL, EMPTY]`처럼 비어 있어도 되는 값을 명시.
- 필수 열 `order_id`: `IsComplete "order_id"`로 널 불허.
- 교육 소재: 같은 열에 `NULL`, `""`, `"   "`이 섞인 작은 표로 어떤 규칙이 무엇을 잡는지 맞혀 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NULL | 값이 없음 |
| EMPTY | 길이 0 문자열 |
| WHITESPACES_ONLY | 공백만 있는 문자열 |
| [DQDL 복합 규칙 평가 방식](#dqdl-composite-rule-evaluation) | 널 허용 or 규칙에 필요한 옵션 |
| [도구별 기능 이름 차이](#dq-tool-function-naming) | 도구마다 완전성 정의가 다름 |

## 더 읽을거리
- [AWS Glue DQDL reference](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — NULL·EMPTY 키워드와 where 절(직접 읽음).
