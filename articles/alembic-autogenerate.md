# Alembic 자동 생성

> `alembic revision --autogenerate`는 **코드의 모델 정의와 실제 DB 스키마를 비교해 마이그레이션 초안을 만들어 주는** 기능이다. 완벽하지 않으므로 **반드시 사람이 검토**해야 한다.

## 쉽게 말하면
교정 프로그램이 두 문서의 차이를 빨간 줄로 표시해 주는 것과 같다. 대부분 맞지만 "이름을 바꾼 것"을 "지우고 새로 쓴 것"으로 읽는 실수를 한다. 빨간 줄을 그대로 승인하면 데이터가 날아갈 수 있다.

## 자세히
(Alembic 공식 "Auto Generating Migrations" 확인)
- **동작**: `env.py`의 `target_metadata`(예: `Base.metadata`)와 DB 현재 상태를 비교해 `versions/`에 후보 파일을 쓴다.
- **자동 감지**: 표·열 추가/삭제, nullable 변경, 인덱스·이름 있는 unique 제약·외래 키의 기본 변경, **열 타입 변경**(기본 켜짐 `compare_type`).
- **옵션으로만 감지**(기본 꺼짐): 서버 기본값 변경(`compare_server_default`), 이름 있는 CHECK 제약 추가/삭제(내용 변경은 감지 못 함).
- **감지 못 함**: **표·열 이름 변경**(삭제+추가로 보임 → 손으로 `rename`으로 고쳐야 함), 이름 없는 제약, 일부 특수 타입(Enum 등), 시퀀스 변경, 일부 독립 제약(PK·EXCLUDE).
- **검토 필수**: 문서도 "완벽하도록 의도되지 않았다"고 말한다. 데이터 이전이 필요하면 스키마 변경 사이에 데이터 마이그레이션을 직접 넣는다.
- **CI용**: `alembic check`는 모델과 DB가 달라 새 upgrade 작업이 필요하면 실패한다.

## 그림으로 보기
```mermaid
flowchart LR
  M["모델 정의 (metadata)"] --> C["비교"]
  D["현재 DB 스키마"] --> C
  C --> R["리비전 초안 생성"]
  R --> H["사람이 검토·수정"]
  H --> U["alembic upgrade head"]
```
```mermaid
flowchart TD
  A["열 이름 변경 감지"] --> B["drop_column + add_column으로 생성됨"]
  B --> C["그대로 실행하면 데이터 손실"]
  C --> D["op.alter_column new_column_name 으로 수정"]
```

## 예시
```bash
alembic revision --autogenerate -m "add user phone"
# versions/xxxx_add_user_phone.py 열어 확인
alembic upgrade head
alembic check   # CI: 모델과 DB 불일치 시 실패
```
- AI가 모델을 고친 뒤 자동 생성한 파일에 `drop_column`이 보이면 **이름 변경인지 정말 삭제인지** 먼저 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| autogenerate | 초안을 만들 뿐, 적용하지 않음 |
| [alembic stamp](#alembic-stamp) | 장부만 기록 |
| 수동 revision | 빈 파일을 직접 작성 |
| [앞으로 고치기 vs 되돌리기](#roll-forward-vs-rollback) | 적용 후 오류 대응 전략 |

## 더 읽을거리
- [Auto Generating Migrations](https://alembic.sqlalchemy.org/en/latest/autogenerate.html) — 감지 범위와 한계.
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) — 기본 흐름.
