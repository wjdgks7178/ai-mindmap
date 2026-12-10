# RLS 성능: select 감싸기

> 정책에서 `auth.uid()`·`auth.jwt()`는 **`(select auth.uid())`** 처럼 감싸 Postgres가 **구문당 한 번만 계산해 캐시**하게 하고, 정책이 거르는 열에는 인덱스를 둔다.

## 쉽게 말하면
계산기를 행마다 누르는 대신 한 번 계산한 결과를 메모해 두고 재사용하는 것이다.

## 자세히
(Supabase RLS 문서 직접 확인.)
- 문서: 정책이 필터링하는 열에 **인덱스**를 둔다.
- `auth.uid()`, `auth.jwt()` 호출을 `(select ...)`로 감싸면 Postgres가 **문장당 한 번 결과를 캐시**할 수 있다.
```sql
-- 느릴 수 있음
using (auth.uid() = user_id)
-- 권장
using ((select auth.uid()) = user_id)
```
- security definer 함수를 쓸 때는 `search_path = ''`로 두고 내부에서 스키마를 명시하며 노출 스키마에 두지 않는다. 정책 순환 참조는 `42P17` 오류가 나며 이 함수로 끊는다.
- 성능 수치는 문서에 없어 실제 데이터로 `EXPLAIN`을 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["auth.uid() 행마다 호출"] --> S["느림"]
  B["(select auth.uid()) 한 번 계산"] --> F["빠름"]
```

## 예시
수십만 행 테이블의 정책을 select로 감싸고 `user_id` 인덱스를 추가한 뒤 EXPLAIN으로 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 감싸기 | 구문당 1회 계산 |
| 인덱스 | 필터 열 조회 가속 |

## 더 읽을거리
- [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 직접 읽음.
