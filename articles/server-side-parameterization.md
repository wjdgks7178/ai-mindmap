# 서버 측 매개변수화

> SQL 문장과 값을 **DB 서버에 따로** 보내 값이 코드로 해석되지 않게 하는 방식. 일부 클라이언트 라이브러리는 "매개변수화처럼 보이지만" 실제로는 값을 문자열에 끼워 넣어 하나의 쿼리로 보내므로 보호가 약해질 수 있다.

## 쉽게 말하면
주문서 양식(문장)과 손님이 적은 내용(값)을 따로 주방에 전달하면, 손님이 "그리고 금고도 열어 줘"라고 써도 그냥 이름 칸의 글자일 뿐이다. 반대로 홀 직원이 손님 글을 양식에 직접 베껴 써서 한 장으로 넘기면 그 문장이 요리사에게 지시로 읽힐 수 있다. 이 직원이 **클라이언트 쪽 문자열 조립**이다.

## 자세히
(OWASP Query Parameterization Cheat Sheet와 PostgreSQL 프로토콜 문서의 확장 질의 절을 직접 읽었다. PHP PDO 에뮬레이션과 문자셋 공격 설명은 검색 결과의 블로그 요약이며 일부 CVE 정보는 제3자 사이트 기반이라 확인하지 못했다.)
- **OWASP**: SQL 인젝션은 공격자 입력이 문장 구조를 바꿀 때 생긴다. 바인드 변수는 DB에게 입력이 **코드가 아니라 데이터**라고 알린다. 문서는 많은 클라이언트 라이브러리가 **문자열 연결로 쿼리를 만든 뒤 서버에 보낸다**고 경고하고, 매개변수화는 서버 측에서 이뤄져야 한다고 한다.
- **프로토콜 수준(PostgreSQL 문서)**: 확장 질의 프로토콜은 **Parse**(쿼리 텍스트, `$1`·`$2` 자리표시자, 한 문장만 허용), **Bind**(자리표시자에 쓸 값), **Execute**로 나뉜다. 값은 Bind 메시지로 와서 쿼리 텍스트와 분리된다. 문서가 이것을 보안 속성이라고 직접 선언하지는 않으며 분리는 설계에서 이해되는 것이다.
- **에뮬레이션의 위험(검색 결과 요약, 원문 미확인)**: PHP PDO의 MySQL 드라이버는 기본적으로 매개변수를 PHP 쪽에서 이스케이프해 SQL 텍스트에 넣은 뒤 한 문자열로 보낸다(에뮬레이션). 이때 클라이언트가 아는 문자셋과 서버가 쓰는 문자셋이 다르면(예: GBK 다중 바이트 문자) 이스케이프의 백슬래시가 문자 일부로 먹혀 따옴표가 열릴 수 있다고 한다. 권고는 DSN에 `charset=utf8mb4`를 명시하고 `PDO::ATTR_EMULATE_PREPARES`를 false로 하는 것이다.
- **서버 측이어도 남는 것**: 테이블·컬럼 이름 같은 식별자와 `ORDER BY` 방향은 바인드할 수 없다. OWASP 페이지는 이를 다루지 않으므로 허용 목록 검증이 필요하다는 일반 원칙을 별도로 적용한다([ORM 원시 쿼리 주의](#orm-raw-query)). 저장 프로시저 안의 동적 SQL도 바인드를 써야 한다(Oracle `EXECUTE IMMEDIATE ... USING`, SQL Server `sp_executesql`).
- **확인 방법(제안)**: 쿼리 로그에서 값이 `$1`처럼 분리돼 오는지, 아니면 값이 박힌 완성된 문장이 오는지 본다. 사용 중인 드라이버의 "native prepared statement" 설정 이름을 문서에서 확인한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 앱
  participant D as DB 서버
  A->>D: Parse: SELECT * FROM u WHERE id = $1
  A->>D: Bind: id = 입력값
  A->>D: Execute
  D-->>A: 결과
```
```mermaid
flowchart LR
  I["입력값"] --> E["클라이언트가 이스케이프 후 문자열에 삽입"]
  E --> Q["완성된 SQL 한 줄 전송"]
  Q --> R["문자셋 불일치 시 우회 위험"]
  I2["입력값"] --> B["서버에 따로 전달 Bind"] --> S["항상 데이터로 취급"]
```

## 예시
- PHP에서 `new PDO("mysql:host=...;dbname=...;charset=utf8mb4", ..., [PDO::ATTR_EMULATE_PREPARES => false])`로 네이티브 준비 문장을 쓴다.
- 리뷰 요령: `execute(`가 `f"..."` 문자열이나 `+` 연결과 함께 있으면 의심하고, 값이 `$1`·`?`·`:name`으로 분리돼 있는지 본다.
- 교육 활용: 로그에서 "분리돼 도착한 쿼리"와 "값이 박힌 쿼리"를 비교해 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 서버 측 준비 문장 | 쿼리와 값이 따로 서버에 전달 |
| 클라이언트 에뮬레이션 | 라이브러리가 이스케이프해 한 문자열로 조립 |
| 이스케이프 | 특수문자를 무력화하는 처리. 문자셋에 의존 |
| [ORM 원시 쿼리 주의](#orm-raw-query) | ORM 안의 직접 SQL에서 같은 원칙 |

## 더 읽을거리
- [OWASP Query Parameterization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) — 매개변수화 원리와 서버 측 경고(직접 읽음).
- [PostgreSQL — Message Flow (Extended Query)](https://www.postgresql.org/docs/current/protocol-flow.html) — Parse/Bind/Execute 흐름(직접 읽음).
