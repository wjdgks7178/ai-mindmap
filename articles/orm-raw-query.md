# ORM 원시 쿼리 주의

> ORM(예: Django·Rails·Prisma)은 기본적으로 쿼리를 **매개변수화**해 SQL 인젝션을 막지만, **원시 SQL(raw query)** 을 직접 쓰는 순간 그 보호가 사라질 수 있다. 사용자 입력을 SQL 문자열에 끼워 넣지 않고 **매개변수로 따로 전달**해야 한다.

## 쉽게 말하면
자동문 출입 시스템(ORM)을 쓰면 누가 와도 문이 알아서 규칙대로 열리지만, **수동 열쇠 구멍(원시 쿼리)** 으로 직접 문을 열 때 손님이 건넨 쪽지를 그대로 열쇠 모양으로 깎아 넣으면 아무 문이나 열린다. 쪽지는 열쇠가 아니라 **"이름표"** 로만 취급해야 한다.

## 자세히
(출처: Django 보안 문서 SQL injection 절, OWASP Query Parameterization Cheat Sheet를 열어 확인, 2026-12-03. 코드 예시는 Django 문서 문구에 대한 설명용 예이며 문서의 코드가 아니다.)
- **ORM 쿼리는 보호됨(Django 문서)**: 쿼리셋은 **쿼리 매개변수화**로 만들어져 SQL 코드와 매개변수가 분리되고, 사용자가 준 값은 DB 드라이버가 이스케이프한다.
- **원시 쿼리는 주의(Django 문서)**: 원시 쿼리나 사용자 정의 SQL을 쓸 수 있지만 **드물게** 써야 하며, 사용자가 제어하는 매개변수는 **반드시 올바르게 이스케이프**해야 한다. 특히 `extra()`와 `RawSQL` 사용에 주의하라고 명시한다.
- **원리(OWASP)**: SQL 인젝션은 공격자 입력이 **문장 구조를 바꿀 때** 생긴다. 매개변수화는 **SQL 텍스트와 값을 따로** 전달해 DB가 값을 **코드가 아닌 데이터**로 다루게 한다. OWASP는 언어별 예(Java `PreparedStatement`, .NET `SqlParameter`, Ruby ActiveRecord 자리표시자, PHP PDO `bindParam`, Rust SQLx 등)를 든다.
- **서버 측에서**: OWASP는 매개변수화가 **서버 측에서** 되어야 한다고 경고한다(클라이언트 라이브러리는 문자열 연결로 쿼리를 만들어 보내는 일이 많다).
- **저장 프로시저**: 정적 쿼리는 자동 바인딩되지만, 프로시저 안에서 **동적 SQL**을 만들면 바인드 변수(Oracle `EXECUTE IMMEDIATE … USING`, SQL Server `sp_executesql`)를 써야 한다.
- **안전/위험 비교(설명용 예)**
```python
# 안전: ORM
Entry.objects.filter(headline=user_input)
# 위험: 입력을 SQL 문자열에 삽입
Entry.objects.raw(f"SELECT * FROM blog_entry WHERE headline = '{user_input}'")
# 안전: 값은 매개변수로 따로
Entry.objects.raw("SELECT * FROM blog_entry WHERE headline = %s", [user_input])
```
- **한계(이번에 확인한 범위 밖)**: 테이블·컬럼 이름 같은 **식별자**는 보통 매개변수로 바인딩할 수 없어 허용 목록으로 검증해야 한다는 것은 일반 지식이며, OWASP의 이 페이지에서는 다루지 않았다 → [허용 목록과 금지 목록](#allowlist-vs-denylist).
- **AI 코드 맥락(일반론)**: AI가 만든 코드는 f-string으로 SQL을 조립하는 경우가 있다. 리뷰에서 `raw(`, `execute(`, `query(` 주변에 문자열 포맷팅이 있는지 검색한다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 입력"] --> Q1["ORM 쿼리셋: 자동 매개변수화"]
  U --> Q2["원시 SQL + f-string"]
  Q1 --> S["안전: 값은 데이터"]
  Q2 --> V["위험: 입력이 SQL 구조를 바꿈"]
```
```mermaid
flowchart TD
  R["원시 쿼리가 필요"] --> P["SQL 텍스트와 값을 분리"]
  P --> P1["%s 자리표시자 + params 리스트"]
```

## 예시
- 위험 입력: `' OR '1'='1` — f-string으로 조립한 쿼리에서는 모든 행이 반환될 수 있다.
- 점검 명령(저장소 검색 아이디어): `grep -rnE "raw\(|execute\(|extra\(|RawSQL" .` 후 주변에 문자열 연결이 있는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ORM 쿼리 | 자동 매개변수화로 안전 |
| 원시 쿼리 | 직접 SQL 작성 — 매개변수 분리가 필수 |
| 문자열 이스케이프 | 우회되기 쉬움(매개변수화가 우선) |
| [매개변수화된 쿼리](#parameterized-query) | 이 원칙의 핵심 |
| [입력 검증](#input-validation) | 보조 방어(허용 목록) |

## 더 읽을거리
- [Django — Security: SQL injection protection](https://docs.djangoproject.com/en/stable/topics/security/) — 쿼리셋 보호와 raw·extra·RawSQL 경고(열어서 확인).
- [OWASP — Query Parameterization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) — 언어별 매개변수화와 서버 측 경고(열어서 확인).
