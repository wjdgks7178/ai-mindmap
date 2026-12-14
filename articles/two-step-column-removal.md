# 컬럼 삭제 2단계 전략

> 사용 중인 DB 컬럼을 한 번에 지우지 않고, **① 코드가 더 이상 그 컬럼을 쓰지 않게 배포 → ② 한참 뒤 컬럼 삭제**의 두 단계로 나눠 안전하게 제거하는 방법.

## 쉽게 말하면
사무실 서랍을 치울 때 먼저 "이 서랍은 쓰지 마세요"라고 공지하고, 아무도 안 쓰는 걸 확인한 뒤 서랍을 버리는 것과 같다. 공지 없이 치우면 서류가 사라진다.

## 자세히
(일반적인 무중단 마이그레이션 관행이며, 이 글에서 특정 도구의 문서를 확인한 것은 아니다. 도구 쪽 근거는 Flyway의 "적용된 마이그레이션은 수정하지 말고 새 마이그레이션으로 앞으로 고쳐라" 지침.)
1. **1단계 — 코드 정리**: 컬럼을 읽거나 쓰는 코드를 모두 제거해 배포한다. 이 상태로 옛 코드(롤백한 버전)와 새 코드가 모두 DB와 호환되는지 확인.
2. **관찰 기간**: 오류·롤백이 없는지 일정 기간 본다. 필요하면 컬럼 이름을 바꿔(`_deprecated`) 숨은 사용처를 드러낸다.
3. **2단계 — 컬럼 삭제**: 별도 마이그레이션 파일로 `DROP COLUMN`. 이 전에 [백업](#db-backup-before-change).
- 이유: 한 번에 하면 **배포 중간 시간대**에 옛 코드가 지워진 컬럼을 찾아 오류가 난다. 롤백도 불가능해진다.
- AI 활용: "이 컬럼을 삭제해 줘"라고 시키면 AI가 한 번에 지우는 마이그레이션을 만들기 쉽다. "2단계 전략으로, 1단계 코드 변경 PR과 2단계 삭제 PR을 분리해 줘"라고 요구한다.

## 그림으로 보기
```mermaid
flowchart LR
  S1["1단계: 코드에서 컬럼 사용 제거·배포"] --> W["관찰 기간"]
  W --> S2["2단계: DROP COLUMN 마이그레이션"]
```
```mermaid
sequenceDiagram
  participant Old as 옛 코드
  participant New as 새 코드
  participant DB as DB
  Note over DB: 컬럼 유지 중
  Old->>DB: 컬럼 사용 가능
  New->>DB: 컬럼 미사용
  Note over DB: 안정화 후 삭제
```

## 예시
- `users.nickname`을 없애려는 경우: ① 앱에서 nickname 읽기·쓰기 코드 삭제 → 배포 ② 2주 뒤 `ALTER TABLE users DROP COLUMN nickname`.
- 삭제 마이그레이션 PR 설명에 "코드 제거 배포일: 12/1, 오류 없음" 근거를 적는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 2단계 삭제 | 코드 먼저, 컬럼 나중 |
| 한 번에 삭제 | 중간 시간대 오류·롤백 불가 |
| [DB 마이그레이션 도구](#migration-tools-flyway) | 삭제를 파일로 관리 |
| 소프트 삭제 | 행을 지우지 않고 표시 |

## 더 읽을거리
- [Versioned migrations (Flyway)](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations) — 앞으로 굴리는(roll forward) 원칙.
