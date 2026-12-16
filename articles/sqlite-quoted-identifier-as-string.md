# SQLite의 인용 식별자 문자열 취급

> SQLite는 큰따옴표로 쓴 이름이 어떤 열·테이블과도 맞지 않으면 **오류 대신 문자열 값으로 취급**한다. 그래서 열 이름 오타가 에러 없이 조용히 잘못된 결과를 만든다.

## 쉽게 말하면
우체부가 "받는 사람: 김철슈"라고 적힌 편지를 보면 "그런 사람 없음"이라고 돌려보내야 하는데, 그냥 "김철슈"라는 글자가 적힌 종이로 취급해 버리는 격이다. 아무도 오류를 모르고 결과만 이상해진다.

## 자세히
SQLite 공식 문서 *Quirks, Caveats, and Gotchas*와 *Keywords*(sqlite.org, 열람 2026-12):
- 표준 SQL은 식별자에 **큰따옴표**, 문자열에 **작은따옴표**를 쓴다. SQLite는 둘 다 받으며, 큰따옴표 이름이 **유효한 식별자와 맞지 않으면 문자열 리터럴로 취급**한다. 문서는 이를 MySQL 3.x 호환을 위해 남은 **"misfeature(잘못된 기능)"**라 부른다.
- 문서 예: `SELECT * FROM users WHERE "nmae" = 'bob';` → 오타 `nmae`가 문자열 `'nmae'`가 되어 `'nmae'='bob'`은 항상 거짓, **에러 없이 0건**.
- **직접 확인(내 실행, 파이썬 sqlite3 3.53.1)**: 같은 테이블에서 `SELECT "nmae" FROM users` → `[('nmae',)]`로 열 대신 문자열이 반환됨. DQS를 끄면(`setconfig(SQLITE_DBCONFIG_DQS_DML, False)`) `no such column: "nmae" - should this be a string literal in single-quotes?` 오류로 바뀌어 **즉시 잡힌다**.
- **끄는 방법(문서)**: 컴파일 시 `-DSQLITE_DQS=0` 권장, 3.29.0(2019-07-10)부터 `sqlite3_db_config()`의 `SQLITE_DBCONFIG_DQS_DDL/DML`로 연결별 해제. 3.27.0(2019-02-07)부터 사용 시 오류 로그에 경고. **3.41.0(2023-02-21)부터 CLI는 기본으로 비활성**(`.dbconfig`로 되돌림).
- **키워드 인용(Keywords 문서)**: 큰따옴표·`[ ]`·백틱은 식별자, 작은따옴표는 문자열. 해석 안 되는 큰따옴표 키워드가 문자열로 처리되는 것에 **의존하지 말라**고 문서가 경고하며, 향후 오류로 바뀔 수 있다. 영어 단어 식별자는 인용하라고 권한다.
- **바이브코딩 점검(제안)**: AI가 만든 SQL을 SQLite에서 돌릴 때 문자열은 **작은따옴표**, 식별자는 큰따옴표 또는 무따옴표로. 쿼리 결과가 "에러 없이 비어 있다"면 오타를 의심.

## 그림으로 보기
```mermaid
flowchart TD
  Q["WHERE \"nmae\" = 'bob'"] --> R{"nmae 열이 있나"}
  R -->|있음| C["열 값 비교"]
  R -->|없음| S["문자열 'nmae'로 취급"]
  S --> Z["항상 거짓: 0건, 에러 없음"]
```
```mermaid
flowchart LR
  D["DQS 켜짐(기본 호환)"] --> Silent["오타가 조용히 통과"]
  O["DQS 꺼짐"] --> Err["no such column 오류로 즉시 발견"]
```

## 예시
```python
c.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)   # 파이썬 3.12+
c.execute('SELECT "nmae" FROM users')                  # 오류로 발견
```
- 교육 활용: "에러가 없다고 맞는 게 아니다"를 보여 주는 디버깅 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 큰따옴표 "x" | 식별자(맞는 이름 없으면 SQLite는 문자열로 폴백) |
| 작은따옴표 'x' | 문자열 리터럴 |
| 백틱·대괄호 | 다른 DB 방식의 식별자 인용(SQLite 허용) |
| [동적 식별자 인용](#dynamic-identifier-quoting) | 이름을 안전하게 인용하는 방법 |

## 더 읽을거리
- [SQLite: Quirks, Caveats, and Gotchas](https://www.sqlite.org/quirks.html) — 큰따옴표 문자열 misfeature.
- [SQLite Keywords](https://www.sqlite.org/lang_keywords.html) — 인용 방식 4가지.
