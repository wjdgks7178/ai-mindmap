# 행 수준 보안(RLS)

> **행 수준 보안(Row Level Security, RLS)**은 DB가 **표의 각 행마다 "누가 보고 고칠 수 있는가"를 규칙(policy)으로 걸어** 두는 기능이다. 규칙이 모든 쿼리에 자동으로 `WHERE`처럼 붙는다.

## 쉽게 말하면
호텔 키카드 시스템과 같다. 같은 복도(표)에 방(행)이 많아도 내 카드는 내 방만 열린다. 앱 코드가 실수해도 문(DB) 자체가 막아 준다.

## 자세히
(PostgreSQL 공식 "Row Security Policies"와 Supabase RLS 가이드 확인)
- **켜기**: `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`. 기본은 꺼짐. 켜고 **정책이 없으면 아무 행도 보이거나 바뀌지 않는다(기본 거부)**. 표 소유자만 켜고 정책을 만들 수 있다.
- **우회 주체**: 슈퍼유저와 `BYPASSRLS` 역할은 항상 우회, 표 소유자도 보통 우회(`FORCE ROW LEVEL SECURITY`로 소유자도 적용). 유니크·외래키 같은 참조 무결성 검사는 항상 RLS를 우회한다.
- **정책**: `CREATE POLICY 이름 ON 표 [FOR SELECT|INSERT|UPDATE|DELETE] TO 역할 USING (...) WITH CHECK (...)`.
  - **`USING`**: 이미 있는 행 중 **보이거나 대상이 될** 것을 정함.
  - **`WITH CHECK`**: **새로 쓰거나 바뀐 행**이 허용되는지 검증. 생략하면 `USING`과 같게 적용.
  - 허용(permissive) 정책들은 **OR**, 제한(restrictive) 정책은 **AND**로 합쳐진다.
- **Supabase 관점**(벤더 가이드)
  - 정책은 DB 안에서 실행되므로 API를 거쳐도 우회되지 않는다. 노출된 스키마의 **모든 표에 RLS를 켜고** 마이그레이션에 SQL을 둔다.
  - 연산별(select/insert/update/delete)로 정책을 따로 쓰고 `for all`을 피한다. **`to 역할`을 꼭 적는다**(없으면 `public`, 즉 `anon` 포함).
  - `auth.uid()`는 JWT의 사용자 ID, 비로그인이면 `null`. `or auth.uid() is null` 같은 분기는 **익명에게 전부 노출**하므로 금지. 권한 데이터는 사용자가 못 바꾸는 `app_metadata`에(사용자가 고칠 수 있는 `user_metadata` 금지).
  - `anon`(로그인 전)·`authenticated`(로그인 후). `to anon using (true)`는 모든 방문자에게 공개.
  - **`service_role`/시크릿 키는 RLS를 우회**하므로 서버에서만 쓴다. 뷰는 기본적으로 RLS를 우회(Postgres 15+는 `security_invoker = true`).
  - 성능: 정책이 거르는 컬럼에 인덱스, `(select auth.uid())`로 감싸 캐시.
  - 흔한 실수: RLS 미설정, `to` 누락, 두 표 정책이 서로를 참조해 `42P17` 무한 재귀(보안 정의자 함수로 끊기), update에 필요한 select 정책 누락, 테스트 생략.
- **주의(PostgreSQL 문서)**: 다른 행·표를 서브쿼리로 참조하는 정책은 `READ COMMITTED`에서 경쟁 조건으로 정보가 샐 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  C["클라이언트 쿼리: SELECT * FROM notes"] --> P["RLS 정책 자동 적용"]
  P --> F["WHERE user_id = auth.uid() 가 붙은 것처럼 동작"]
  F --> R["내 행만 반환"]
```
```mermaid
flowchart TD
  S["표에 RLS 켬"] --> Q{"적용되는 정책 있음?"}
  Q -->|"없음"| D["기본 거부: 0행"]
  Q -->|"있음"| E["USING·WITH CHECK 평가"]
  E --> O["허용 정책 OR / 제한 정책 AND"]
```

## 예시
```sql
alter table notes enable row level security;

create policy "own notes read"
  on notes for select to authenticated
  using ( (select auth.uid()) = user_id );

create policy "own notes insert"
  on notes for insert to authenticated
  with check ( (select auth.uid()) = user_id );
```
- AI가 만든 Supabase 앱 점검: 표마다 RLS가 켜졌는지, `anon` 키로 `select`했을 때 남의 데이터가 나오지 않는지 직접 요청해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RLS | DB 안에서 행 단위로 제한 |
| 앱 코드의 `WHERE` | 코드를 우회하면 무력 |
| GRANT(권한) | 표·연산 단위, 행은 구분 못 함 |
| service_role | RLS 우회 키(서버 전용) |
| [BaaS](#baas-backend-as-a-service) | RLS가 핵심 보안 장치인 서비스 형태 |

## 더 읽을거리
- [PostgreSQL: Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) — 기본 동작·USING/WITH CHECK.
- [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 실무 규칙과 실수 목록(벤더 문서).
