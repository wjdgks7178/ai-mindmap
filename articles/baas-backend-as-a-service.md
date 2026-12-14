# BaaS(백엔드 서비스)

> 로그인, 데이터베이스, 파일 저장, 실시간 기능 같은 **백엔드를 직접 만들지 않고 서비스로 빌려 쓰는** 방식. Supabase, Firebase 등이 대표적이다.

## 쉽게 말하면
식당을 열 때 주방 설비를 전부 직접 사지 않고 공유 주방을 빌리는 것과 같다. 프런트(홀)에 집중하고, 요리 인프라는 월 이용료로 쓴다.

## 자세히
Supabase 공식 아키텍처 문서를 확인했다.
- **Supabase**: **Postgres 위에 만든 오픈소스 백엔드**. Postgres를 추상화하지 않고 전체 권한을 노출한다. 구성: ① **Postgres DB**(핵심) ② **Auth(GoTrue)**: 사용자 관리와 JWT 발급, Postgres 보안 규칙과 연동 ③ **Storage**: S3 호환 객체 저장소, 메타데이터는 Postgres에 ④ **Realtime**: WebSocket 기반 접속자 현황·메시지 방송·DB 변경 스트리밍 ⑤ **Edge Functions**: Deno 런타임의 서버 측 코드.
- **자동 생성 API**: PostgREST가 DB를 REST API로, `pg_graphql` 확장이 GraphQL API로 바꿔 서버 코드를 짜지 않고도 엔드포인트를 얻는다.
- **행 수준 보안(RLS)**: Postgres 기능으로 테이블 행마다 접근 규칙을 정의. Auth 토큰과 연동되어 자동 생성 API와 직접 DB 접근에 **같은 정책**이 적용된다.
- 장단점(일반론): 빠른 개발, 운영 부담 감소 ↔ 공급사 의존·비용 증가·세부 통제 제한.
- 바이브코딩 맥락: AI가 만든 프런트 앱에 BaaS를 붙이면 **정적 호스팅 + BaaS**만으로 로그인·DB가 있는 앱을 만들 수 있다. 단 **RLS를 켜지 않으면 데이터가 노출**될 수 있어 반드시 점검한다(일반 권고).

## 그림으로 보기
```mermaid
flowchart LR
  F["프런트(브라우저)"] --> API["자동 생성 API"]
  F --> AU["Auth: 로그인"]
  F --> ST["Storage: 파일"]
  API --> DB["Postgres + RLS"]
```
```mermaid
flowchart TD
  U["사용자 토큰(JWT)"] --> R["RLS 정책 확인"]
  R -->|"허용된 행만"| D["응답"]
```

## 예시
- 할 일 앱: 정적 호스팅 프런트 + Supabase Auth(로그인) + `todos` 테이블(RLS로 본인 행만 접근).
- 교육용 프로토타입에서 서버를 직접 운영하지 않고 로그인·저장 기능 시연.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BaaS | 백엔드 기능 묶음을 빌림 |
| [서버리스 함수](#serverless-functions) | 내가 쓴 코드를 필요할 때 실행 |
| 자체 서버 | 전부 직접 운영 |
| [GitHub Pages](#github-pages-hosting) | 정적 파일만 호스팅 |

## 더 읽을거리
- [Supabase Architecture](https://supabase.com/docs/guides/getting-started/architecture) — 구성 요소.
