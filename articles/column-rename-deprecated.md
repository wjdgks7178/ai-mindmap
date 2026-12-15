# _deprecated로 이름 바꾸기

> 컬럼을 지우기 전에 **이름을 `old_col_deprecated`처럼 바꿔 두고 얼마간 지켜보는** 기법이다. 아직 그 컬럼을 쓰는 코드·뷰·리포트가 있으면 **오류로 드러나** 안전하게 찾아낼 수 있다.

## 쉽게 말하면
창고 물건이 정말 안 쓰이는지 확신이 없을 때 바로 버리지 않고 "버릴 예정" 딱지를 붙여 구석에 옮겨 두는 것과 같다. 필요한 사람이 찾으러 오면 그제서 알게 되고, 한 달 아무도 안 오면 버린다.

## 자세히
- 배경: 컬럼 삭제는 되돌리기 어렵다. 일반적인 안전 순서는 **expand → migrate → contract**다. Prisma 공식 가이드의 예(불리언 `published` → 열거형 `status`): ① 새 필드를 옆에 추가(expand), ② 기존 행을 스크립트로 옮김(트랜잭션 안에서), ③ 코드가 새 필드만 쓰게 한 뒤 옛 필드를 스키마에서 제거(contract), ④ 배포 후 로그 관찰. 공식 가이드는 백업과 운영 사본 테스트도 권한다. (이 가이드엔 `_deprecated` 이름 변경 단계는 없다.)
- **`_deprecated` 기법**(검색에서 한 위키 글만 명시 — 업계 표준이라 단정하지 말 것): 이름을 바꾸면 컬럼명을 **명시한** 쿼리는 즉시 오류를 내서 수정하게 만들고, `SELECT *`는 조용히 그 열을 못 받는다. 표에도 `표이름_DEPRECATED_날짜`처럼 붙이고 합의한 기간 뒤 삭제한다.
- **숨은 사용처 찾기**(여러 글의 공통 조언)
  - 앱 코드 검색은 ORM 생성 접근·직렬화기·동적 쿼리를 놓칠 수 있다.
  - DB 쪽도 본다: 뷰 정의(`information_schema.views`의 `view_definition LIKE '%열이름%'`), 트리거, 저장 프로시저, BI·리포트 쿼리.
  - 단계적 폐기: 폐기 표시 → 쓰기 중단 → 일정 기간 쓰기 없음 확인 → 읽기 중단 → 읽기 없음 확인 → 삭제.
- **주의**: 이름 변경은 배포 순서와 맞물린다. 앱이 옛 이름을 아직 쓰는 상태에서 먼저 바꾸면 장애가 난다. 앱을 먼저 새 열만 쓰게 배포한 뒤 바꾼다. 이름 변경이 잠금·뷰 자동 갱신에 주는 영향은 DB 종류마다 다르다.

## 그림으로 보기
```mermaid
flowchart LR
  A["새 컬럼 추가"] --> B["데이터 복사·이중 기록"]
  B --> C["앱이 새 컬럼만 사용"]
  C --> D["옛 컬럼 _deprecated로 이름 변경"]
  D --> E["관찰 기간 오류·알림 확인"]
  E -->|"사용처 발견"| F["수정 후 이름 원복 또는 갱신"]
  E -->|"없음"| G["컬럼 삭제"]
```
```mermaid
flowchart TD
  X["숨은 사용처 후보"] --> X1["앱 코드"]
  X --> X2["뷰·트리거·프로시저"]
  X --> X3["BI·리포트 쿼리"]
  X --> X4["외부 연동·내보내기 스크립트"]
```

## 예시
```sql
-- 앱 배포로 읽기·쓰기를 모두 중단한 뒤
ALTER TABLE users RENAME COLUMN nickname TO nickname_deprecated;
-- 2~4주 오류 로그 확인 후
ALTER TABLE users DROP COLUMN nickname_deprecated;
```
- 뷰 점검: `SELECT table_name FROM information_schema.views WHERE view_definition LIKE '%nickname%';`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `_deprecated` 이름 변경 | **일부러 깨뜨려** 사용처를 찾는 중간 단계 |
| 바로 DROP | 되돌리기 어려움 |
| [2단계 컬럼 삭제](#two-step-column-removal) | 이 기법이 속한 상위 절차 |
| [복원 테스트](#restore-test) | 삭제 전 안전망 확인 |

## 더 읽을거리
- [Prisma: Expand and contract](https://www.prisma.io/docs/orm/prisma-migrate/workflows/expand-and-contract) — 단계별 예시.
- [Liquibase: Expand-contract pattern](https://www.liquibase.com/technical-glossary/expand-contract-pattern) — 패턴 개요(검색 결과로 확인, 본문은 열지 않음).
