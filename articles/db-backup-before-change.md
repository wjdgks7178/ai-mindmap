# 변경 전 백업

> DB 구조나 데이터를 바꾸기 **전에 되돌릴 수 있는 백업**을 만들고, 복원이 되는지까지 확인하는 습관. 마이그레이션에서 가장 싼 보험이다.

## 쉽게 말하면
이사 전에 가구 사진을 찍고 귀중품을 따로 챙겨 두는 것과 같다. 일이 틀어져도 원래 상태로 돌아갈 수 있어야 안심하고 옮긴다.

## 자세히
(일반 운영 관행이며 특정 도구 문서를 확인한 것은 아니다. Alembic에는 `downgrade`가 있으나 데이터 삭제는 되돌리지 못할 수 있다는 점이 핵심 이유다.)
- **왜**: 마이그레이션 도구의 `downgrade`는 **구조**를 되돌리지만, `DROP COLUMN`·`DELETE`로 사라진 **데이터**는 되돌리지 못한다. Flyway 문서도 적용된 변경은 새 마이그레이션으로 앞으로 고치라고 한다 → 되돌리기에 의존하기 어렵다.
- **절차(제안)**: ① 스냅샷·덤프 생성(관리형 DB의 스냅샷 기능 또는 `pg_dump` 같은 도구) ② **복원 테스트**(다른 환경에 실제로 복원해 열려 보기) ③ 변경 적용 ④ 문제 시 복원 또는 앞으로 고치기 ⑤ 백업 보관 기간 정하기.
- **적용 전 점검**: 스테이징에서 먼저 실행, 소요 시간·잠금 영향 확인, `alembic current` 같은 명령으로 현재 버전 확인.
- 개인정보가 담긴 백업은 접근 권한·암호화·보관 기간을 관리한다.

## 그림으로 보기
```mermaid
flowchart LR
  B["백업·스냅샷"] --> R["복원 테스트"]
  R --> A["마이그레이션 적용"]
  A --> V{"정상?"}
  V -->|"아니오"| RS["복원 또는 앞으로 고치기"]
```
```mermaid
flowchart TD
  D["downgrade"] --> S["구조 되돌림"]
  D --> L["삭제된 데이터는 못 되돌림"]
  BK["백업"] --> RC["데이터 복구 가능"]
```

## 예시
- 운영 DB의 컬럼 삭제 전날 스냅샷을 만들고, 새 DB 인스턴스로 복원해 행 수를 비교.
- AI가 만든 `DROP TABLE` 마이그레이션을 발견하면 실행을 멈추고 백업 여부부터 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 백업 | 데이터 복사본 |
| downgrade | 구조를 되돌리는 스크립트 |
| 복제(replica) | 실시간 사본. 실수도 복제됨 |
| [장부 테이블](#schema-migrations-table) | 적용 이력 |

## 더 읽을거리
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) — upgrade/downgrade.
- [Versioned migrations (Flyway)](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations) — 앞으로 굴리기.
