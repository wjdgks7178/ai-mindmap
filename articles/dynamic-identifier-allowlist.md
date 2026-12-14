# 동적 식별자 허용 목록

> 테이블 이름·컬럼 이름·`ASC`/`DESC` 같은 SQL 키워드는 **매개변수 바인딩으로 넣을 수 없다.** 사용자가 정렬 기준이나 열을 고르게 해야 한다면 **미리 정한 고정 값 목록(허용 목록)에서만 고르게** 하고 나머지는 거부한다.

## 쉽게 말하면
식당에서 손님이 "오늘의 수프를 고르세요"를 **자유 서술**이 아니라 **메뉴판의 번호**로만 고르게 하는 것이다. 메뉴판에 없는 요청은 받지 않으면 주방이 이상한 주문에 휘둘리지 않는다.

## 자세히
(OWASP "SQL Injection Prevention Cheat Sheet"를 2026-12-14에 읽었다.)
- **왜 바인딩이 안 되나(OWASP)**: 매개변수는 **값**만 표현한다. 테이블 이름, 컬럼 이름, `ASC`·`DESC` 같은 키워드는 구조의 일부라서 매개변수로 만들 수 없다. 이를 문자열로 이어 붙이면 인젝션 구멍이 된다.
- **해법: 허용 목록 매핑(OWASP)**: 사용자의 선택을 **애플리케이션이 소유한 고정 값**으로 매핑하고 그 외는 거부한다. 문서의 예: `switch`로 `"room"`을 `roomTable`에, `"floor"`를 `floorTable`에 매핑하고, 요청된 정렬 방향을 리터럴 `ASC` 또는 `DESC`로 매핑한다.
- **파이썬 예(이 지도의 작성)**
  ```python
  SORTABLE = {"name": "name", "created": "created_at"}   # 허용 목록
  DIRECTIONS = {"asc": "ASC", "desc": "DESC"}

  col = SORTABLE.get(user_col)
  direction = DIRECTIONS.get(user_dir.lower())
  if col is None or direction is None:
      raise ValueError("invalid sort")
  sql = f"SELECT * FROM items ORDER BY {col} {direction}"   # 값이 아닌 고정 문자열만 삽입
  ```
  f-string을 쓰더라도 삽입되는 것은 **사용자 입력이 아니라 허용 목록의 고정 문자열**이다.
- **검증은 바인딩을 대체하지 못함(OWASP)**: 허용 목록은 **식별자**용이고 **데이터 값**은 여전히 바인딩한다.
- **리뷰 항목(OWASP의 취지)**: 신뢰할 수 없는 값이 바인딩되는지, 동적 식별자와 정렬 방향이 **고정 매핑**에서 오는지 확인한다.
- **저장 프로시저에서도(OWASP)**: 프로시저 내부의 동적 SQL에서 식별자는 인용 함수(예: PostgreSQL의 `format('%I', ...)`)나 허용 목록을 써야 한다([프로시저 속 동적 SQL](#stored-procedure-dynamic-sql)).
- **AI 코드 점검(해석)**: "정렬 기준을 사용자가 고르게" 하는 기능은 AI가 f-string으로 만들기 쉽다. 허용 목록 규칙을 프롬프트에 명시한다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 선택: 'created'"] --> M{"허용 목록에 있나?"}
  M -- "예" --> F["고정 문자열 created_at 삽입"]
  M -- "아니오" --> R["거부"]
```
```mermaid
flowchart TD
  V["값 (데이터)"] --> B["바인딩"]
  I["이름·키워드 (구조)"] --> A["허용 목록 매핑"]
```

## 예시
| 입력 | 처리 |
|---|---|
| `sort=created&dir=desc` | `ORDER BY created_at DESC` |
| `sort=name; DROP TABLE users` | 허용 목록에 없음 → 거부 |
| `dir=sideways` | 거부 |
- 교육 소재: 자유 입력과 선택지 입력의 보안 차이를 폼 설계로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 바인딩 | 데이터 값을 안전하게 전달 |
| 허용 목록 | 이름·키워드 같은 구조 요소를 고정 값으로 제한 |
| 이스케이프 | 비권장(방언 의존) |
| [f-string SQL](#fstring-sql-smell) | 위험한 직접 삽입. 허용 목록 값만 예외 |

## 더 읽을거리
- [SQL Injection Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — 식별자·정렬 방향 허용 목록(직접 읽음).
