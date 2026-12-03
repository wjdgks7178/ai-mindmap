# 행 수준 보안 (RLS)

> 데이터베이스 테이블의 **행(row) 단위로 "누가 어떤 행을 읽고 쓸 수 있는가"를 DB 자체가 강제**하는 기능이다. 앱 코드가 아니라 DB가 막으므로, 프런트에서 DB를 직접 호출하는 구조(BaaS, 예: Supabase)에서 데이터 유출을 막는 핵심 방어선이다. (아래는 Supabase·PostgreSQL 기준)

## 쉽게 말하면
사무실 서류함에서 직원마다 **자기 서랍만 열리게** 자물쇠를 다는 것이다. 서랍 앞에 "남의 건 보지 마세요"라는 안내문(앱 코드)만 붙이면 누군가 직접 열 수 있지만, 서랍 자체에 자물쇠(RLS)가 있으면 열리지 않는다.

## 자세히
(출처: Supabase 공식 문서 "Row Level Security"를 열어 확인, 2026-12-03. 권장 설정은 버전과 프로젝트 설정에 따라 다를 수 있다.)
- **켜기**: 노출된 스키마의 **모든 테이블**에 `alter table ... enable row level security;`. 문서 경고: "RLS가 없는 노출 스키마의 테이블은 권한(grant)이 있는 어떤 역할이든 읽고 쓸 수 있다." RLS를 켜고 정책이 없으면 **기본 거부**(공개용 키로는 데이터가 안 나옴). 정책은 grant를 없애지 않으므로 `anon`·`authenticated`의 기본 grant를 회수하고 필요한 것만 돌려주는 방식을 권한다.
- **정책(policy)**: 모든 쿼리에 붙는 `WHERE` 절처럼 동작한다. **작업별로 정책을 하나씩** 쓴다(`for all` 지양): `SELECT`=`using`, `INSERT`=`with check`, `UPDATE`=`using`(기존 행)+`with check`(결과 행), `DELETE`=`using`. 항상 `to authenticated`/`to anon`처럼 **역할을 명시**한다(생략하면 `anon` 포함 public에 적용).
- **역할과 신원**: `anon`(로그아웃 요청), `authenticated`(로그인 요청). `auth.uid()`는 요청한 사용자의 ID(JWT에 `sub`가 없으면 `null`). `or auth.uid() is null` 같은 분기를 넣지 말 것 — 사용자 ID 없는 요청에 모든 행이 반환된다. 권한 판단용 `auth.jwt()`는 사용자가 못 바꾸는 **`raw_app_meta_data`** 에서만 쓴다(`raw_user_meta_data`는 사용자가 수정 가능).
- **우회**: `service_role`(비밀 키)은 `bypassrls`라 RLS를 건너뛴다 → **서버에서만** 쓰고 브라우저에 노출 금지. **뷰(view)** 는 기본적으로 RLS를 우회하므로 Postgres 15+에서 `security_invoker = true`를 설정한다.
- **성능**: 정책이 거르는 컬럼에 인덱스, `auth.uid()`는 `(select auth.uid())`로 감싸 행마다가 아니라 문장당 한 번 평가되게 한다.
- **SECURITY DEFINER 함수**: 정책이 다른 테이블(멤버십 등)을 읽어야 할 때 사용하되 `search_path = ''`로 두고 이름에 스키마를 붙이며 노출 스키마에는 두지 않는다.
- **테스트**: `supabase/tests/`에 pgTAP로 역할별 허용·거부 케이스를 쓰고 `supabase test db`로 실행.
- **AI 바이브코딩 맥락(일반론)**: AI가 만든 Supabase 앱에서 RLS를 안 켜 놓고 배포해 다른 사용자의 데이터가 조회되는 사고가 흔하다. 출시 전 "모든 테이블에 RLS와 정책이 있나"가 첫 점검이다 → [IDOR](#idor).

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 A 요청"] --> DB["테이블 + RLS 정책"]
  DB --> R1["A의 행만 반환"]
  X["RLS 없음"] --> ALL["모든 행 노출"]
```
```mermaid
flowchart TD
  P["정책 작성"] --> S["SELECT: using"]
  P --> I["INSERT: with check"]
  P --> UP["UPDATE: using + with check"]
  P --> D["DELETE: using"]
```

## 예시
```sql
alter table todos enable row level security;

create policy "own todos select" on todos
  for select to authenticated
  using ( (select auth.uid()) = user_id );

create policy "own todos insert" on todos
  for insert to authenticated
  with check ( (select auth.uid()) = user_id );
```
테스트: 계정 A로 로그인해 B의 행 ID를 조회해 비어 있는지 확인(계정 2개로 시험 → [권한 테스트](#authz-testing)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RLS | DB가 행 단위로 접근을 강제 |
| 앱 코드의 권한 검사 | 우회되면(직접 API 호출) 무력화 |
| 열 권한(grant) | 테이블·열 단위 허용(행 구분 불가) |
| [IDOR](#idor) | RLS 부재 시 흔한 취약점 |
| service_role 키 | RLS를 우회하므로 서버 전용 |

## 더 읽을거리
- [Supabase — Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 활성화·정책 작성·역할·성능·테스트(열어서 확인).
