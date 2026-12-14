# Flyway·Alembic 같은 마이그레이션 도구

> DB 구조 변경을 **번호 매긴 스크립트 파일**로 관리하고 순서대로 한 번씩 적용해 주는 도구. Flyway(여러 언어·SQL 중심)와 Alembic(SQLAlchemy, 파이썬)이 대표적이다.

## 쉽게 말하면
건축 도면 개정 이력을 관리하는 것과 같다. "v1 → v2 → v3" 순서로 공사하고, 어느 환경이 어느 버전인지 추적한다.

## 자세히
공식 문서를 확인했다.
- **Flyway 버전형 마이그레이션**: 파일명 예 `V001.002__NewTwitterColumn.sql`. 버전은 **고유**해야 하고 **숫자 순서**로 실행. 설명 부분은 사람용. `flyway_schema_history`에 적용 이력과 **체크섬** 저장. 이미 하위 환경에 적용된 마이그레이션은 **수정하지 말고** 새 버전을 만들어 **앞으로 굴려(roll forward)** 고치라는 것이 문서의 지침. 이 페이지엔 undo 설명이 없다.
- **Alembic**: SQLAlchemy 프로젝트용. `alembic init alembic`으로 환경 생성(`alembic.ini`, `env.py`, `script.py.mako`, `versions/`). `alembic revision -m "..."`으로 리비전 파일을 만들고 `upgrade()`/`downgrade()`를 채운다. `alembic upgrade head`(전부 적용), `alembic downgrade -1`(한 단계 되돌리기).
- 선택 기준(제안): 파이썬+SQLAlchemy면 Alembic, 언어 무관 SQL 중심이면 Flyway. 팀이 쓰는 ORM·언어에 맞춘다.
- AI 활용: AI가 SQL·리비전 파일을 생성하더라도 **스테이징에서 적용해 보고**, [백업](#db-backup-before-change) 후 운영에 적용한다.

## 그림으로 보기
```mermaid
flowchart LR
  V1["V1__init.sql"] --> V2["V2__add_col.sql"] --> V3["V3__index.sql"]
  V3 --> DB["DB: 이력 테이블로 상태 추적"]
```
```mermaid
flowchart TD
  M["이미 적용된 마이그레이션에 실수 발견"] --> N["수정 금지"]
  N --> R["새 버전으로 앞으로 고치기"]
```

## 예시
```
db/migration/V1__create_users.sql
db/migration/V2__add_email_to_users.sql
```
- 파이썬 웹앱: `alembic revision --autogenerate -m "add email"`(자동 생성은 일반 기능, 결과를 반드시 읽어 검토).

## 헷갈리는 것과 비교
| | Flyway | Alembic |
|---|---|---|
| 생태계 | 언어 무관(주로 SQL) | 파이썬·SQLAlchemy |
| 스크립트 | V번호__설명.sql | 파이썬 리비전 파일 |
| 이력 | flyway_schema_history | alembic_version |
| [장부 테이블](#schema-migrations-table) | 이력 저장 방식 |

## 더 읽을거리
- [Versioned migrations (Flyway)](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations) — 버전 규칙.
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) — 명령.
