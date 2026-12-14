# 마이그레이션 장부 테이블

> 마이그레이션 도구가 DB 안에 만들어 두는 **"어디까지 적용했는지" 기록 테이블**. Alembic은 `alembic_version`, Flyway는 `flyway_schema_history`를 쓴다.

## 쉽게 말하면
공사 일지다. "1단계 완료, 2단계 완료…"를 적어 두면 다음 공사 때 어디서부터 시작할지, 이미 한 공사를 또 하지 않는지 알 수 있다.

## 자세히
Alembic 튜토리얼과 Flyway 문서를 확인했다.
- **Alembic**: 처음 `upgrade`를 실행할 때 `alembic_version` 테이블이 없으면 만들고, **현재 리비전 식별자**를 저장한다. 이 값을 보고 아직 적용 안 된 마이그레이션을 정한다. 리비전 파일에는 고유 ID와 이전 리비전을 가리키는 `down_revision`이 있어 **순서**가 정해진다. `upgrade()`는 변경 적용, `downgrade()`는 되돌리기.
- **Flyway**: `flyway_schema_history`에 적용된 버전별 마이그레이션과 각각의 **체크섬**을 기록. 적용된 마이그레이션이 이후 변경되면 체크섬 불일치로 **실수로 수정한 것**을 잡아낸다.
- 효과: 환경(개발·스테이징·운영)마다 같은 스크립트를 돌려도 **각각 정확히 한 번씩** 적용된다.
- 주의: 이 테이블을 직접 지우거나 고치면 도구가 상태를 잘못 안다. 수정이 필요하면 도구 명령(예: Alembic `stamp` — 일반 지식)을 쓴다.
- 현재 상태 확인: Alembic `alembic current`, `alembic history`.

## 그림으로 보기
```mermaid
flowchart LR
  F["마이그레이션 파일들"] --> T["도구 실행"]
  T --> D["DB 변경"]
  T --> H["장부 테이블에 기록"]
  H --> N["다음 실행: 미적용분만"]
```
```mermaid
flowchart TD
  C["적용된 파일 수정"] --> X["Flyway: 체크섬 불일치 오류"]
```

## 예시
```bash
alembic upgrade head    # 미적용 리비전을 모두 적용, alembic_version 갱신
alembic current         # 현재 리비전 확인
```
- AI가 만든 마이그레이션을 운영에 적용하기 전에 `current`로 현재 상태를 확인하는 습관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 장부 테이블 | 적용 이력 저장 |
| 마이그레이션 파일 | 변경 내용 |
| 백업 | 데이터 복사본 |
| [DB 마이그레이션](#db-migration) | 상위 개념 |

## 더 읽을거리
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) — alembic_version, 명령.
- [Versioned migrations (Flyway)](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations) — 체크섬과 이력.
