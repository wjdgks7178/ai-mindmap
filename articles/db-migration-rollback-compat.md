# DB 마이그레이션과 롤백 호환

> 코드를 이전 배포로 롤백해도 데이터베이스 스키마는 그대로 새 상태이므로, 이전 코드가 새 스키마에서도 동작해야 롤백이 안전하다. 이를 위해 스키마 변경을 확장→이전→수축(expand-contract)의 단계로 나눠 하위 호환을 유지한다.

## 쉽게 말하면
집 리모델링 중에 "예전 문 배치로 돌아가기"가 가능하려면 예전 문도 남겨 둔 채 새 문을 추가해야 한다. 예전 문을 먼저 부숴 버리면 되돌아갈 곳이 없다. DB 컬럼 이름을 바꿀 때도 옛 컬럼을 바로 지우면 롤백한 코드가 깨진다.

## 자세히
(출처: Martin Fowler "Parallel Change", Vercel Instant Rollback 문서를 열어 확인, 2026-12-04. 롤백과의 연결은 Fowler 글이 명시하지 않아 내 추론이다.)
- **롤백이 못 되돌리는 것**: Vercel 문서는 롤백 확인 단계에서 현재·이전 배포가 쓰는 **외부 API·DB·CMS의 동작이 바뀌었을 수 있다**고 상기시킨다. 롤백은 서비스 코드(빌드)만 되돌리고 데이터베이스는 되돌리지 않는다([git revert와 롤백 차이](#git-revert-vs-rollback)).
- **Parallel change(expand and contract)**: 하위 비호환 변경을 세 단계로 안전하게 수행한다. ① **Expand**: 새 버전을 옛 버전과 나란히 추가(기존 클라이언트는 계속 동작) ② **Migrate**: 클라이언트를 점진적으로 새 버전으로 이전 ③ **Contract**: 아무도 옛 버전을 쓰지 않으면 제거. 두 버전이 공존하므로 중간에 소비자가 깨지지 않고 각 단계를 독립 배포할 수 있다. 옛 경로가 남아 있어 문제 시 되돌리기가 쉬워질 것이다(글 자체의 논의가 아닌 추론). 글은 공급자가 이전 기간 두 버전을 모두 지원해야 하고 수축 단계를 끝내는 규율이 필요하다고 경고한다.
- **컬럼 이름 변경 예(글의 예시가 아닌 설명용)**: `username` → `user_name`: ① `user_name` 추가, 두 컬럼에 모두 쓰고 기존 행 채우기 ② 앱 코드가 `user_name`을 읽도록 점진 배포 ③ 읽는 코드가 없으면 `username` 삭제.
- **롤백 호환 규칙(제안)**: 직전 코드 버전이 현재 스키마에서 동작해야 한다. 그러려면 컬럼 삭제·이름 변경·NOT NULL 추가 같은 파괴적 변경은 코드 배포와 같은 릴리스에 넣지 않고 수축 단계를 한 릴리스 뒤로 미룬다.
- **에이전트 시사점**: AI가 마이그레이션을 쓸 때 한 번에 `DROP COLUMN`을 만들지 않도록 규칙을 둔다(CLAUDE.md·훅으로 `DROP`·`RENAME` 포함 마이그레이션은 확인 요구, [훅 matcher](#hook-matcher)).

## 그림으로 보기
```mermaid
flowchart TD
  E["Expand: 새 컬럼 추가·이중 쓰기"] --> M["Migrate: 코드가 새 컬럼을 읽음"]
  M --> C["Contract: 옛 컬럼 삭제"]
  E -.->|"이 사이에 롤백해도 옛 코드 동작"| OK["안전"]
  C -.->|"이후 롤백하면 옛 코드가 깨짐"| X["위험"]
```
```mermaid
flowchart LR
  R["롤백: 코드만 이전 버전"] --> D["DB는 새 스키마 그대로"]
  D --> Q{"이전 코드가 새 스키마에서 동작?"}
```

## 예시
컬럼 `username`을 `user_name`으로 바꾸는 3개 릴리스: v1에서 `user_name` 추가+이중 쓰기, v2에서 읽기를 `user_name`으로 전환, v3(충분한 안정 기간 뒤)에서 `username` 삭제. v2 장애 시 v1로 롤백해도 데이터가 호환된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 롤백 호환 | 이전 코드가 새 스키마에서 동작하는가 |
| expand-contract | 호환을 유지하는 변경 방식 |
| [운영 도메인 자동 연결 해제](#auto-assign-domains-off) | 롤백 뒤 배포 흐름 |
| [장애 복구 순서](#incident-recovery-order) | 복구 절차 전체 |

## 더 읽을거리
- [Parallel Change (Martin Fowler)](https://martinfowler.com/bliki/ParallelChange.html) — expand·migrate·contract(열어서 확인).
- [Instant Rollback (Vercel Docs)](https://vercel.com/docs/instant-rollback) — DB·외부 API 상기 안내(열어서 확인).
