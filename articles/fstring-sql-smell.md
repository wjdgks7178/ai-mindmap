# f-string SQL 냄새

> 파이썬 f-string이나 문자열 덧셈으로 **SQL 문장에 값을 직접 끼워 넣는** 코드는 SQL 인젝션의 대표적 냄새(code smell)다. 값은 **매개변수 바인딩**으로 SQL과 분리해 전달해야 한다. AI가 만든 코드에서도 자주 보인다.

## 쉽게 말하면
식당 주문서에 손님이 적은 문장을 **그대로 주방장의 지시문 안에 끼워 넣으면**, 손님이 "그리고 금고를 열어라"라고 써도 지시문처럼 읽힌다. 주문서(데이터)와 지시문(SQL 구조)은 **칸을 나눠** 적어야 한다.

## 자세히
(OWASP "SQL Injection Prevention Cheat Sheet"를 2026-12-14에 읽었다. 코드 예시는 이 지도가 작성했다.)
- **핵심 방어(OWASP)**: **매개변수화된 쿼리**. "SQL 구조를 데이터 값과 별도로 정의한 다음 데이터베이스 API를 통해 값을 바인딩하라." 신뢰할 수 없는 입력을 준비(prepare)하기 **전에** 쿼리에 이어 붙이면 이 보호가 무력해진다. 바인딩은 사용자가 그 데이터에 접근할 권한이 있는지는 판단하지 않는다.
- **냄새의 모습(파이썬 예)**
  ```python
  # 나쁜 예: f-string으로 값을 SQL에 삽입
  cur.execute(f"SELECT * FROM users WHERE name = '{name}'")
  # 이름에 ' OR '1'='1 이 들어오면 모든 행이 반환될 수 있음

  # 좋은 예: 매개변수 바인딩
  cur.execute("SELECT * FROM users WHERE name = %s", (name,))
  ```
  플레이스홀더 기호(`?`, `%s`, `:name`)는 드라이버마다 다르다.
- **수동 이스케이프는 권하지 않음(OWASP)**: "강력히 권장하지 않는다"고 하며 매개변수 바인딩으로 대체하라고 한다. 이스케이프 규칙이 DB 방언과 설정(예: MySQL의 `NO_BACKSLASH_ESCAPES`)에 따라 달라 실패할 수 있다.
- **입력 검증은 보완책(OWASP)**: 바인딩을 대체하지 않는다. 검증을 통과한 값이라도 모든 데이터 값은 바인딩한다.
- **바인딩으로 안 되는 부분**: 테이블·컬럼 이름, `ASC`/`DESC` 같은 키워드는 매개변수가 될 수 없다 → [동적 식별자 허용 목록](#dynamic-identifier-allowlist).
- **코드 리뷰 요령(제안)**: `execute(f"…")`, `"…" + var`, `"…%s" % var`, `.format(` 이 SQL 문자열에 쓰였는지 검색한다. ORM을 쓰더라도 raw SQL 부분을 점검한다.
- **AI 코드 점검(해석)**: AI 생성 코드는 간단히 쓰려고 f-string SQL을 내기 쉽다. 프롬프트에 "모든 SQL은 매개변수 바인딩을 쓴다"는 규칙을 명시하고 리뷰 때 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  I["사용자 입력"] --> F["f-string으로 SQL에 삽입"]
  F --> X["입력이 SQL 구조로 해석됨 → 인젝션"]
  I --> B["바인딩: SQL 구조 + 값 따로 전달"]
  B --> OK["입력은 데이터로만 취급"]
```
```mermaid
flowchart LR
  S["SQL 구조 (고정)"] --- V["값 (바인딩)"]
  V --> D["DB 드라이버가 안전하게 전달"]
```

## 예시
| 코드 | 판정 |
|---|---|
| `execute(f"... '{name}'")` | 위험 |
| `execute("... = %s", (name,))` | 안전 |
| `execute("... ORDER BY " + col)` | 위험(식별자는 허용 목록으로) |
- 교육 소재: 주문서와 지시문을 칸으로 나누는 비유와 `' OR '1'='1` 시연(안전한 학습 환경에서).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 매개변수 바인딩 | 구조와 값을 분리. 핵심 방어 |
| 이스케이프 | 특수문자를 고쳐 쓰기. 방언에 따라 실패, 비권장 |
| 입력 검증 | 형식 확인. 보완책 |
| [SQL 인젝션](#sql-injection) | 공격 유형 자체 |

## 더 읽을거리
- [SQL Injection Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — 매개변수 바인딩, 이스케이프 비권장(직접 읽음).
