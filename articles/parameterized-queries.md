# 매개변수화된 쿼리

> SQL 문장(코드)과 사용자 입력(데이터)을 분리해서 보내는 방식. 쿼리에는 `?` 같은 자리표시자만 쓰고 값은 따로 전달하므로, 입력이 SQL 문법으로 해석되지 않아 SQL 인젝션을 구조적으로 막는다.

## 쉽게 말하면
편지 양식(쿼리 틀)에 빈칸을 두고 이름은 별도 종이로 건네는 것이다. 이름 종이에 "그리고 금고도 열어라"라고 써도 그냥 이름 글자일 뿐 명령으로 읽히지 않는다. 문자열을 이어 붙이는 방식은 이름 종이를 편지 본문에 풀로 붙여 한 문장으로 만드는 것이라 명령이 섞여 들어간다.

## 자세히
(출처: OWASP Query Parameterization Cheat Sheet를 열어 확인, 2026-12-04. 표로 제시한 재현 결과는 이 세션에서 SQLite로 직접 돌린 것이다.)
- **원리(OWASP)**: 개발자는 자리표시자가 있는 쿼리를 쓰고 사용자 입력은 따로 보내, 데이터베이스가 입력을 문장의 일부가 아닌 **값**으로 취급한다. SQL 인젝션은 공격자 코드가 "웹 애플리케이션 SQL 문장의 구조를 바꾸는" 것인데, 매개변수화된 입력은 SQL로 파싱되지 않아 쿼리 논리를 바꿀 수 없다.
- **예(OWASP, Java)**: `SELECT account_balance FROM user_data WHERE user_name = ?` + `pstmt.setString(1, custname)`. PHP(PDO)는 `:name`·`:value`와 `bindParam`.
- **저장 프로시저**: 같은 주의가 필요하다. 프로시저가 동적 SQL을 만든다면 입력을 바인드 변수로 넘긴다(Oracle `EXECUTE IMMEDIATE … USING`, SQL Server `sp_executesql`).
- **서버 쪽에서**: 클라이언트 라이브러리가 쿼리를 보내기 전에 문자열을 이어 붙이는 경우가 많아 매개변수화는 서버(드라이버 수준)에서 실제로 이뤄져야 한다고 문서가 지적한다.
- **직접 재현(SQLite, 입력 `x' OR '1'='1`)**: 문자열 연결 쿼리는 `[('kim','A'),('lee','B')]`(전체 행 유출), 매개변수화 쿼리는 `[]`(일치 없음).
- **한계(문서·일반 지식)**: 입력 검증·출력 인코딩·권한 확인을 대체하지 않으며 서로 보완한다([서버 측 검증](#server-side-validation)). 테이블·컬럼 이름이나 정렬 방향처럼 자리표시자로 못 바꾸는 부분은 OWASP SQL Injection Prevention 치트시트가 다루는 별도 방식(허용 목록 등)이 필요한데, 이 페이지에는 없어 이번에 확인하지 못했다.
- **AI 시사점(제안)**: AI가 만든 데이터 접근 코드가 f-string·문자열 연결로 SQL을 만드는지 리뷰한다. 에이전트의 DB 도구도 자유 SQL 대신 매개변수화된 고정 쿼리를 노출하면 안전하다([실수 방지형 도구 설계](#poka-yoke-tools)).

## 그림으로 보기
```mermaid
flowchart TD
  C["문자열 연결: ... WHERE name='" + 입력 + "'"] --> X["입력이 SQL 문법으로 해석 → 인젝션"]
  P["매개변수화: WHERE name=?  + 값 따로"] --> OK["입력은 값으로만 처리"]
```
```mermaid
sequenceDiagram
  participant A as 앱
  participant D as DB
  A->>D: 쿼리 틀 (자리표시자만)
  A->>D: 값 x' OR '1'='1 (별도 전달)
  D-->>A: 이름이 정확히 그 문자열인 행만 검색 → 0건
```

## 예시
```python
# 위험
cur.execute("SELECT * FROM u WHERE name='" + name + "'")
# 안전
cur.execute("SELECT * FROM u WHERE name=?", (name,))
```
입력 `x' OR '1'='1` — 위쪽은 모든 행, 아래쪽은 0건(이 세션 SQLite 실행 결과).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 매개변수화된 쿼리 | 코드·데이터 분리로 인젝션 차단 |
| 입력 이스케이프 | 문자를 변환해 막으려 함(누락 위험) |
| [서버 측 검증](#server-side-validation) | 값의 형식·범위 확인 |
| [허용 목록 vs 거부 목록](#allowlist-vs-denylist) | 거부 목록 필터는 인젝션을 못 막음 |

## 더 읽을거리
- [Query Parameterization Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) — 원리, Java·PHP 예, 저장 프로시저(열어서 확인).
- [Input Validation Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) — 검증은 매개변수화를 대체하지 않음(열어서 확인).
