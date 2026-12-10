# 작업별 RLS 정책

> Supabase 문서는 RLS 정책을 **`select`·`insert`·`update`·`delete` 작업마다 따로, 대상 역할(`to`)을 명시**해 쓰라고 한다. `select`·`delete`는 `using`, `insert`는 `with check`, `update`는 둘 다 쓴다.

## 쉽게 말하면
도서관에서 "열람"과 "대출"과 "반납"에 각각 다른 규칙을 두는 것이다. 한 규칙으로 모두 처리하면 허점이 생긴다.

## 자세히
(Supabase RLS 문서 직접 확인.)
- **grant와 policy는 역할이 다르다**: grant는 역할이 테이블에서 그 작업을 할 수 있는지, policy는 **어느 행**에 적용되는지. 정책을 추가해도 기본 grant는 사라지지 않으니 필요 없는 `anon`, `authenticated`의 grant는 회수한다.
- 노출된 스키마의 테이블은 **RLS를 켜야** 한다. 문서 경고: RLS 없는 테이블은 grant가 있는 모든 역할이 읽고 쓸 수 있다.
- `update`가 의도대로 동작하려면 일치하는 **`select` 정책도 필요**하다.
- `auth.uid()`는 `anon` 요청에서 `null`이다. `or auth.uid() is null` 분기를 넣으면 모든 행이 노출될 수 있다.
- JWT 클레임: 권한 결정에는 `raw_app_meta_data`, 사용자가 바꿀 수 있는 `raw_user_meta_data`는 쓰지 말 것.
```sql
create policy "own rows" on notes for select to authenticated using ((select auth.uid()) = user_id);
```

## 그림으로 보기
```mermaid
flowchart TD
  T["테이블 RLS 켬"] --> S["select: using"]
  T --> I["insert: with check"]
  T --> U["update: using + with check"]
  T --> D["delete: using"]
```

## 예시
메모 테이블: 본인 행만 조회, 본인 id로만 삽입, 본인 행만 수정·삭제.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| using | 기존 행 조건 |
| with check | 새·변경 행 조건 |

## 더 읽을거리
- [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 직접 읽음.
