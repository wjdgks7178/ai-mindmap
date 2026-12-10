# 뷰 security_invoker

> Postgres 뷰는 기본적으로 **뷰 소유자 권한**으로 실행되어 RLS를 우회할 수 있다. Postgres 15+에서는 **`security_invoker = true`** 로 호출자 권한·RLS를 따르게 한다.

## 쉽게 말하면
창구 직원이 자기 권한으로 서류를 꺼내 주면 손님 권한을 넘어선 서류가 나갈 수 있다. 손님 권한으로 꺼내게 해야 한다.

## 자세히
(Supabase RLS 문서 직접 확인. 뷰의 기본 소유자 권한 동작은 Postgres 일반 지식으로, 이 문서에서 그 문장을 직접 읽지는 않았다.)
- 문서: **Postgres 15+** 에서는 뷰에 `security_invoker = true`를 설정한다.
- 더 오래된 버전에서는 뷰에 대한 접근을 회수하거나 **노출되지 않은 스키마**에 뷰를 둔다.
```sql
create view my_notes with (security_invoker = true) as select * from notes;
```
- 노출된 스키마의 뷰는 API로 바로 조회될 수 있으므로 RLS와 권한을 같이 점검한다.

## 그림으로 보기
```mermaid
flowchart TD
  V["뷰 조회"] --> I{"security_invoker?"}
  I -->|true| R["호출자 RLS 적용"]
  I -->|false| O["소유자 권한 → RLS 우회 가능"]
```

## 예시
집계용 뷰를 만들 때 security_invoker를 켜고, 필요 없는 역할의 grant는 회수.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| invoker | 호출자 권한 |
| 기본(소유자) | 소유자 권한, 우회 위험 |

## 더 읽을거리
- [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 직접 읽음.
