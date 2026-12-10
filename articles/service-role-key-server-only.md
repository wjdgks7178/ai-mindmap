# service_role 키 서버 전용

> Supabase의 **비밀 키(레거시 `service_role` 키)는 RLS를 우회**하므로 서버에서만 쓰고 브라우저·앱 번들에 넣으면 안 된다.

## 쉽게 말하면
마스터키는 건물 관리실 금고에만 두고, 방문객이 쓰는 카드키(공개 키)와 섞지 않는 것이다.

## 자세히
(Supabase RLS 문서 직접 확인.)
- 문서: 비밀 키(또는 레거시 `service_role` 키)는 **RLS를 우회**한다.
- 로그인한 사용자의 액세스 토큰을 실은 요청은 여전히 **그 사용자의 RLS 정책** 아래서 실행된다.
- 따라서 서버 환경 변수에만 두고, 클라이언트 코드·공개 저장소·프론트엔드 번들에는 절대 넣지 않는다([12-factor 설정](#config-vs-code)).
- 노출됐다면 즉시 [폐기·교체](#rotate-leaked-secret).
- AI 코딩 에이전트가 만든 앱에서 가장 흔한 실수 중 하나(일반 관찰)이므로 점검 항목에 넣는다.

## 그림으로 보기
```mermaid
flowchart LR
  C["브라우저: 공개 키 + 사용자 토큰"] --> R["RLS 적용"]
  S["서버: 비밀 키"] --> B["RLS 우회"]
```

## 예시
Edge Function에서만 service_role 키를 읽고 클라이언트는 사용자 JWT로 호출.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 공개 키 | RLS 적용 |
| 비밀 키 | RLS 우회, 서버 전용 |

## 더 읽을거리
- [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) — 직접 읽음.
