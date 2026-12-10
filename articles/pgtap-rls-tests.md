# pgTAP RLS 테스트

> **pgTAP로 테이블마다 RLS 정책을 시험**해, 허용돼야 할 것은 되고 막혀야 할 것은 막히는지 확인한다.

## 쉽게 말하면
출입문 잠금장치는 설치만 하지 말고 "열려야 할 사람은 열리고 막혀야 할 사람은 막히는지" 실제로 시험해 봐야 한다.

## 자세히
(Supabase RLS 문서 직접 확인.)
- 테스트 파일 위치 `supabase/tests/`, 실행 `supabase test db`.
- 역할 전환: `set local role`, 사용자 모의: `set local request.jwt.claim.sub`.
- 거부 검증: `throws_ok` 또는 `is_empty`. **허용된 쓰기는 `returning`으로 확인**(문서가 `lives_ok`보다 권장).
- 모든 테이블에 대해 사용자 A가 B의 행을 못 보는지, `anon`이 아무 것도 못 쓰는지 등을 검사한다.
- AI가 만든 마이그레이션을 배포하기 전 CI에서 이 시험을 돌린다(일반 응용).

## 그림으로 보기
```mermaid
flowchart TD
  T["테스트"] --> R["set local role authenticated"]
  R --> U["sub=사용자 A"]
  U --> Q["B의 행 select → 빈 결과"]
```

## 예시
```sql
select is_empty($$select * from notes where user_id = 'B'$$, 'A cannot read B');
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pgTAP | DB 단위 테스트 |
| E2E 테스트 | 화면까지 포함 |

## 더 읽을거리
- [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 직접 읽음.
