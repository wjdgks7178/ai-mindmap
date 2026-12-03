# SQL 백엔드의 NULL 처리

> SQL은 NULL을 "**알 수 없는 값**"으로 다뤄서 `a NOT IN ('A','B')` 같은 조건이 NULL 행에서 **참도 거짓도 아닌 '알 수 없음'**이 되어 걸러진다. pandas는 결측(NaN/None)을 `~isin`에서 "집합 밖"으로 세므로, **같은 검증 규칙이 백엔드에 따라 위반 건수가 달라질 수** 있다.

## 쉽게 말하면
설문에서 "빈칸"을 "틀린 답"으로 칠지 "무응답이라 채점 제외"로 칠지가 채점 방식마다 다르다. SQL은 빈칸을 "모름"으로 보고 제외하고, pandas의 어떤 연산은 빈칸을 "집합 밖 값"으로 센다. 같은 시험지를 다른 채점기에 넣으면 점수가 달라진다.

## 자세히
(PostgreSQL 공식 비교 함수 문서를 직접 읽고, 글쓴이가 `sqlite3`와 pandas로 직접 실행해 확인했다. 데이터 10행 `["A","B",None,"C","A",None,"B","D","A","B"]`: 결측 2, 집합 `{A,B}` 안 6, 밖 2.)
- **원리(PostgreSQL 문서 직접 읽음)**: "일반 비교 연산자는 입력 중 하나가 NULL이면 참·거짓이 아닌 **NULL('알 수 없음')**을 낸다. 예: `7 = NULL`도 `7 <> NULL`도 NULL." NULL이 NULL과 같은지도 모르므로 `expression = NULL`을 **쓰지 말고** `IS NULL`·`IS NOT NULL`을 쓰라고 한다. NULL을 일반 값처럼 비교하려면 **`IS [NOT] DISTINCT FROM`**(둘 다 NULL이면 `IS NOT DISTINCT FROM`이 참)을 쓴다. 호환용 `transform_null_equals` 설정이 있으나 SQL 표준에 맞게 고치라고 권한다.
- **직접 실행한 결과**:

| 질의 | 건수 |
|---|---|
| pandas `~df.a.isin(["A","B"])` | **4**(결측 2행을 집합 밖으로 셈) |
| pandas `notna() & ~isin` | 2 |
| SQL `a NOT IN ('A','B')` | **2**(NULL 행은 알 수 없음이라 제외) |
| SQL `a NOT IN ('A','B') OR a IS NULL` | 4 |
| SQL `a = NULL` | 0(항상 알 수 없음) |
| SQL `a IS NULL` | 2 |
| SQL `count(a)` / `count(*)` | 8 / 10(`count(열)`은 NULL을 세지 않음) |
| SQL `a NOT IN ('A', NULL)` | **0**(목록에 NULL이 있으면 어떤 값도 참이 되지 않음) |

  같은 데이터·같은 규칙 의도("집합 밖 값")인데 pandas 한 방식은 4, SQL은 2를 냈다. 목록 안에 NULL이 들어 있으면 `NOT IN`이 **전부 거짓**이 되는 함정도 확인됐다.
- **검증 도구에서 보이는 모습**: 앞서 GX 0.18.22의 pandas 백엔드로 `expect_column_values_to_be_in_set`을 돌렸을 때 결측 2행은 위반으로 세지 않고 **제외**했고(위반 2, 결측 2 따로 보고) `unexpected_percent`의 분모도 결측을 뺀 값이었다([missing과 unexpected의 차이](#missing-vs-unexpected-fields)). 즉 **검증 도구는 결측을 규칙 단계에서 따로 처리**해 백엔드 차이를 줄이려 한다. 다만 **SQL 백엔드에서도 정확히 같은지는 이번에 직접 확인하지 못했다**(SQLAlchemy 설치가 실패해 SQL 백엔드 GX 실행은 못 했다).
- **점검 방법(제안)**: ① 같은 샘플을 pandas와 SQL 두 백엔드로 검증해 `missing`·`unexpected` 건수를 비교한다 ② 결측 처리를 **명시적으로**: 결측은 `not_be_null` 규칙이 맡고, 값 규칙은 결측을 제외한다는 약속을 스위트에 적는다([Expectation 스위트 설계](#expectation-suite-design)) ③ 직접 SQL로 검증 쿼리를 짤 때는 `IS NULL` 처리와 `NOT IN`의 NULL 함정을 점검 ④ 분모(전체 vs 결측 제외)를 보고서에 표기한다.
- **함정**: `NOT IN (서브쿼리)`의 서브쿼리 결과에 NULL이 섞이면 **전체 결과가 비는** 오류가 흔하다. `NOT EXISTS`나 `IS DISTINCT FROM`으로 바꾸는 편이 안전하다.

## 그림으로 보기
```mermaid
flowchart TD
  R["NULL 행"] --> P["pandas ~isin → 집합 밖(참)"]
  R --> S["SQL NOT IN → 알 수 없음 → 제외"]
  P --> C1["위반 4"]
  S --> C2["위반 2"]
  C1 --> X["같은 규칙, 다른 건수"]
  C2 --> X
```
```mermaid
flowchart LR
  Q["a NOT IN ('A', NULL)"] --> U["모든 행이 알 수 없음"]
  U --> Z["결과 0행"]
```

## 예시
```sql
SELECT count(*) FROM t WHERE a NOT IN ('A','B');                 -- 2 (NULL 제외)
SELECT count(*) FROM t WHERE a NOT IN ('A','B') OR a IS NULL;    -- 4
SELECT count(*) FROM t WHERE a IS DISTINCT FROM 'A';             -- NULL도 '다름'으로 셈(PostgreSQL)
```
- 업무 장면: 같은 고객 테이블의 "허용 등급 외 값" 건수가 노트북(pandas)과 데이터 웨어하우스(SQL)에서 다르게 나와 보고서가 충돌할 때, NULL 처리 차이부터 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SQL NULL | 알 수 없음(삼값 논리) |
| pandas NaN/None | 비교·집합 연산에서 일반 값처럼 다뤄질 수 있음 |
| `IS NULL` | NULL 여부를 정확히 묻는 서술 |
| [missing과 unexpected](#missing-vs-unexpected-fields) | 검증 결과의 결측·위반 필드 구분 |

## 더 읽을거리
- [Comparison Functions and Operators (PostgreSQL 문서)](https://www.postgresql.org/docs/current/functions-comparison.html) — NULL 비교·`IS DISTINCT FROM`(직접 읽음).
