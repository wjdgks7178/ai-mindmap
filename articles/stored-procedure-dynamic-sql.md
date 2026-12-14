# 저장 프로시저의 동적 SQL

> 저장 프로시저(DB에 저장된 함수)를 **매개변수로 호출**하는 것은 호출 자체만 보호한다. **프로시저 안에서 문자열을 이어 붙여 만든 동적 SQL**은 여전히 인젝션에 취약하므로 그 내부에도 **바인드 변수나 식별자 인용**이 필요하다.

## 쉽게 말하면
경비실에 출입 신청서를 접수할 때 신청서는 안전하게 받았어도(호출 보호), 경비실 안에서 그 내용을 **그대로 읽어 방송 지시문에 붙여 넣으면**(내부 동적 SQL) 신청서에 쓴 문장이 방송 명령이 되어 버린다.

## 자세히
(OWASP "SQL Injection Prevention Cheat Sheet"를 2026-12-14에 읽었다.)
- **OWASP의 경고**: "프로시저 인자를 바인딩하는 것은 **호출**을 보호할 뿐, 프로시저 **안에서 구성하는 동적 SQL**을 보호하지 않는다." 그래서 저장 프로시저를 쓴다고 자동으로 안전하지 않다.
- **안전한 작성(OWASP)**: 프로시저 내부에서는 ① **정적 SQL에 매개변수**를 쓰거나 ② 내부 동적 쿼리에서도 **데이터 값을 바인딩**한다. 예: PostgreSQL은 `EXECUTE ... USING`으로 값을 바인딩하고, `format('%I', ...)`으로 **식별자를 인용**한다.
- **PostgreSQL 예(개념, 이 지도의 작성)**
  ```sql
  -- 위험: 값을 문자열로 이어 붙임
  EXECUTE 'SELECT * FROM items WHERE name = ''' || p_name || '''';

  -- 안전: 값은 USING으로 바인딩, 식별자는 %I로 인용
  EXECUTE format('SELECT * FROM %I WHERE name = $1', p_table) USING p_name;
  ```
  식별자도 가능하면 [허용 목록](#dynamic-identifier-allowlist)과 함께 쓴다.
- **리뷰 시 점검(OWASP)**: 바깥 프로시저 호출만 보지 말고 **프로시저 본문 안의 동적 SQL**을 확인한다. 신뢰할 수 없는 값은 바인딩되는지, 동적 식별자와 정렬 방향은 고정 매핑에서 오는지 본다.
- **한계(해석)**: 프로시저가 권한 상승(`SECURITY DEFINER` 등)으로 실행된다면 인젝션 피해가 더 커질 수 있다. 이 부분은 OWASP 문서에서 직접 확인하지 않았다.
- **AI 코드 점검(해석)**: AI가 만든 마이그레이션·프로시저 코드에 문자열 연결(`||`, `CONCAT`) 동적 SQL이 있는지 검색한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["앱: CALL proc(?, ?) (바인딩)"] --> P["프로시저 본문"]
  P --> Q{"본문에서 문자열 이어 붙임?"}
  Q -- "예" --> X["인젝션 가능"]
  Q -- "아니오 (정적 SQL·USING)" --> OK["안전"]
```
```mermaid
flowchart LR
  A["호출 보호 ≠ 내부 보호"] --> B["본문까지 검토"]
```

## 예시
| 프로시저 본문 | 판정 |
|---|---|
| `SELECT ... WHERE name = p_name` (정적 SQL) | 안전 |
| `EXECUTE ... USING p_name` | 안전 |
| `EXECUTE '... ' \|\| p_name` | 위험 |
- 교육 소재: "안전한 문"으로 들어와도 "안쪽 방"이 열려 있으면 소용없다는 보안의 층 개념.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 저장 프로시저 호출 바인딩 | 호출 인자 보호 |
| 프로시저 내부 동적 SQL | 별도로 바인딩·인용 필요 |
| [동적 식별자 허용 목록](#dynamic-identifier-allowlist) | 이름·키워드 안전 처리 |
| [f-string SQL](#fstring-sql-smell) | 앱 코드의 같은 문제 |

## 더 읽을거리
- [SQL Injection Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — 저장 프로시저 경고, EXECUTE USING, format('%I')(직접 읽음).
