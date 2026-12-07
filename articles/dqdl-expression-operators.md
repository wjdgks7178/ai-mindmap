# DQDL 표현식 연산자

> DQDL에서 규칙의 결과를 참/거짓으로 바꿔 주는 조건식들: 비교, between, in, matches, now(), with threshold 등.

## 쉽게 말하면
"평균이 얼마인가?"는 숫자 답이지만 품질 검사는 "합격/불합격"이 필요하다. 표현식은 "80~100 사이여야 한다"처럼 숫자 답을 합격 기준으로 바꿔 주는 문장 조각이다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Expressions 절, 2026-12-07 열람. 실행하지 않음.)
- **필요한 이유(문서)**: 규칙 유형이 불리언을 내지 않으면 표현식을 매개변수로 줘야 한다. 예: `Mean "colA" between 80 and 100`. `IsUnique`, `IsComplete`처럼 이미 불리언인 규칙은 표현식이 필요 없다.
- **지원 표현식(문서 표)**:

| 표현식 | 의미 | 예 |
|---|---|---|
| `= x`, `!= x` | 같음/다름 | `Completeness "colA" = "1.0"` |
| `> x`, `< x`, `>= x`, `<= x` | 비교 | `ColumnValues "colA" > 10` |
| `between x and y` | 범위(숫자·날짜 전용) | `Mean "colA" between 8 and 100` |
| `not between x and y` | 범위 밖 | `ColumnValues "colA" not between "2022-05-31" and "2022-06-30"` |
| `in [a, b, c]`, `not in [...]` | 집합 소속 | `ColumnValues "colA" in [1, 2, 3]` |
| `matches /…/`, `not matches` | 정규식 | `ColumnValues "colA" matches "[a-zA-Z]*"` |
| `now()` | 날짜식(ColumnValues 전용) | `ColumnValues "load_date" > (now() - 3 days)` |
| `... with threshold` | 조건 만족 값의 비율 | `ColumnValues "colA" in ["A","B"] with threshold > 0.8` |

- **문서 내 표기 불일치**: `between` 설명에는 "범위(exclusive)", `not between`에는 "범위(inclusive)"라고 쓰여 있어 경계 포함 여부가 서로 반대처럼 읽힌다. 경계 값의 처리는 직접 작은 데이터로 확인해야 한다(문서 모호).
- **with threshold**: ColumnValues, ColumnDataType, CustomSQL에서만 쓰이며 where 절이 있으면 where를 threshold 앞에 둔다.
- **동적 규칙**: 표현식 값 자리에 `last()`·`avg(last(5))`를 쓸 수 있다. → [집계 함수](#dqdl-last-aggregation-functions)

## 그림으로 보기
```mermaid
flowchart LR
    M["지표(평균 등)"] --> E["표현식: between 80 and 100"] --> B["참/거짓 → 규칙 통과/실패"]
```

```mermaid
flowchart TB
    X["표현식 종류"] --> C1["비교"]
    X --> C2["범위"]
    X --> C3["집합"]
    X --> C4["정규식"]
    X --> C5["시간: now()"]
```

## 예시
- `ColumnValues "email" matches "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+"` — 이메일 형태 검사(형식 예시이며 문서의 정규식 문법에 맞는지는 시험 필요).
- `ColumnValues "load_date" > (now() - 3 days)` — 최근 3일 안에 적재된 값(문서 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 표현식 | 지표를 참/거짓으로 바꿈 |
| 규칙 유형 | 무엇을 측정할지(Mean, Completeness 등) |
| with threshold | 값의 비율로 판정 |
| [NULL·EMPTY 키워드](#dqdl-null-empty-whitespace) | 빈 값 판별용 특수 값 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Supported DQDL expressions
