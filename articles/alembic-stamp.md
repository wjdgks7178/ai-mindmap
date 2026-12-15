# alembic stamp

> `alembic stamp`는 **마이그레이션을 실행하지 않고, 데이터베이스의 버전 장부(`alembic_version`)에만 "지금 이 리비전이다"라고 도장을 찍는** 명령이다.

## 쉽게 말하면
책의 책갈피만 옮기는 일이다. 페이지를 실제로 읽은 건 아닌데, "나는 여기까지 읽은 걸로 치자"고 표시해 둔다. 이미 직접 만든 DB를 마이그레이션 도구에 "현재 최신"이라고 알려 줄 때 쓴다.

## 자세히
(Alembic 공식 문서의 Tutorial·Cookbook·Commands API 확인)
- Alembic은 DB 안의 `alembic_version` 표에 현재 리비전을 저장한다. `upgrade`는 이 표를 읽어 현재 위치에서 목표까지의 `upgrade()`를 순서대로 실행한다. 표가 없으면 만든다.
- **`stamp`**: 장부에 지정한 리비전을 기록할 뿐 **스키마는 바꾸지 않는다.** 시그니처: `command.stamp(config, revision, sql=False, tag=None, purge=False)`.
  - `revision`: 리비전 ID, `head`/`heads`(최신), `base`(장부의 모든 리비전 제거), 목록(여러 브랜치 헤드).
  - `--sql`: 적용 대신 SQL만 출력. `--purge`: 도장 전에 장부 항목을 모두 지움.
- **언제 쓰나**
  1. Cookbook 사례: `create_all()`로 새 DB를 한 번에 만든 뒤 `stamp head`로 "이미 최신"이라 알려, 이후엔 새 마이그레이션만 적용되게 한다.
  2. 이미 운영 중인 DB에 Alembic을 뒤늦게 도입할 때, 현재 스키마와 일치하는 리비전에 도장.
  3. 장부가 어긋났을 때 수리(수동으로 스키마를 고친 뒤 장부만 맞춤).
- **위험**: 실제 스키마와 다른 리비전에 도장을 찍으면 이후 `upgrade`가 존재하는 표를 또 만들려다 실패하거나, 반대로 필요한 변경을 건너뛴다. 찍기 전 `alembic current`와 실제 스키마를 비교한다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 일반["upgrade"]
    A["장부: rev1"] --> B["스키마 변경 실행"] --> C["장부: rev2"]
  end
  subgraph 도장["stamp"]
    D["장부: rev1"] --> E["스키마는 그대로"] --> F["장부: rev2로 기록만"]
  end
```
```mermaid
flowchart TD
  S["create_all로 새 DB 생성"] --> T["alembic stamp head"]
  T --> U["이후 변경은 revision + upgrade"]
```

## 예시
```bash
alembic current            # 지금 장부 확인
alembic stamp head         # 최신으로 표시만
alembic stamp base --purge # 장부 비우기(주의)
alembic stamp head --sql   # 실행 없이 SQL만 보기
```
- 바이브코딩으로 만든 앱의 개발 DB가 `create_all()`로 만들어져 있으면, 마이그레이션 도입 첫날 `stamp head`로 시작점을 맞춘다.

## 헷갈리는 것과 비교
| 명령 | 차이 |
|---|---|
| `alembic upgrade head` | 스키마를 **실제로 바꾸고** 장부 갱신 |
| `alembic stamp head` | 장부만 갱신 |
| `alembic current` | 장부를 **읽기만** |
| [마이그레이션 장부](#schema-migrations-table) | stamp가 건드리는 표 |

## 더 읽을거리
- [Alembic Commands API](https://alembic.sqlalchemy.org/en/latest/api/commands.html) — stamp 파라미터.
- [Alembic Cookbook](https://alembic.sqlalchemy.org/en/latest/cookbook.html) — 처음부터 최신 DB 만들기.
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) — alembic_version·current.
