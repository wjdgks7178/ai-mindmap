# OAuth 기초

> 사용자가 **비밀번호를 앱에 넘기지 않고**, 앱이 사용자의 자원(메일·캘린더·API)에 **제한된 권한만 빌려 쓰게** 하는 위임 표준(RFC 6749, OAuth 2.0). AI 에이전트가 외부 서비스에 접속할 때(MCP 등)도 같은 틀을 쓴다.

## 쉽게 말하면
호텔 직원에게 내 방 마스터키를 맡기는 대신, **"청소만 가능, 오늘 하루만 유효한 카드키"**를 프런트에서 발급받아 주는 것이다. 직원은 카드키로만 들어가고, 나는 언제든 카드를 취소할 수 있다.

## 자세히
(RFC 6749 본문, 직접 읽음)
- **네 역할**: ① 자원 소유자(resource owner, 보통 사용자) ② 자원 서버(보호된 데이터를 가진 서버, 액세스 토큰을 받음) ③ 클라이언트(대신 접근하려는 앱) ④ 인가 서버(사용자를 인증하고 동의를 받아 토큰을 발급).
- **인가 코드 방식(4.1절) 5단계**: (A) 클라이언트가 브라우저를 인가 엔드포인트로 보내며 client ID·scope·**state**·리다이렉트 URI를 전달 → (B) 인가 서버가 사용자를 인증하고 허용/거부 확인 → (C) 허용하면 짧은 수명의 **인가 코드**와 같은 state를 리다이렉트 URI로 돌려보냄 → (D) 클라이언트가 코드를 토큰 엔드포인트에 보내 교환(클라이언트 인증, 리다이렉트 URI 포함) → (E) 서버가 검증하고 **액세스 토큰**(선택적으로 **리프레시 토큰**) 발급.
- **토큰**: 액세스 토큰은 자원 서버에 제시하는 자격으로 범위·수명이 정해져 있고 클라이언트에게는 보통 불투명한 문자열. 리프레시 토큰은 만료된 액세스 토큰을 새로 받는 데만 쓰며 **인가 서버에만 보내고** 자원 서버에는 보내지 않는다. 발급은 선택.
- **리다이렉트 URI**: 절대 URI이며 프래그먼트 없음. 공개 클라이언트는 **사전 등록**하고, 서버는 요청 값을 등록값과 비교하며 검증에 실패하면 그 URI로 리다이렉트하지 않아야 한다.
- **scope**: 공백으로 구분된 대소문자 구분 문자열 목록. 서버가 요청보다 **적게** 줄 수 있고, 다르면 응답에 알려야 한다 → 최소 권한 원칙([scope 최소화](#oauth-scope-minimization)).
- **state**: 요청과 응답을 짝지어 **CSRF를 막는** 값 → [state 파라미터](#oauth-state-param).
- **다른 grant**: 암묵(implicit, 토큰이 URL 조각에 노출되는 위험)·자원 소유자 비밀번호(고신뢰 한정, 비밀번호를 앱이 받음)·**클라이언트 자격 증명**(사용자 없이 앱 자신으로 접근).
- 보강: 공개 클라이언트(모바일·SPA)의 코드 가로채기는 [PKCE](#pkce)로 막는다(RFC 7636).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant U as 사용자(브라우저)
    participant C as 클라이언트 앱
    participant A as 인가 서버
    participant R as 자원 서버
    C->>U: 인가 엔드포인트로 이동 (scope, state, redirect_uri)
    U->>A: 로그인·동의
    A->>U: redirect_uri?code=...&state=...
    U->>C: 코드 전달
    C->>A: 코드 교환 요청
    A->>C: 액세스 토큰(+리프레시 토큰)
    C->>R: 액세스 토큰으로 API 호출
```
```mermaid
flowchart LR
    RO["자원 소유자"] --- AS["인가 서버"]
    AS --- CL["클라이언트"]
    CL --- RS["자원 서버"]
```

## 예시
- AI 비서가 내 구글 캘린더를 읽을 때: `scope=calendar.readonly`만 동의하면 일정 읽기는 되지만 일정 삭제는 불가능하다.
- 공개 클라이언트의 안전 장치 예: RFC 7636 부록 예시의 `code_verifier`(43자) `dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk`를 SHA-256 후 base64url하면 `code_challenge`는 `E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM`(직접 계산 확인).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인증(Authentication) | 누구인가. OAuth는 **인가(권한 위임)**가 본업 |
| [OAuth·SSO](#oauth-sso) | SSO 로그인에는 OIDC 같은 계층을 얹음 |
| API 키 | 영구적·전권 경향. OAuth 토큰은 범위·수명 제한 |
| [PKCE](#pkce) | 인가 코드 가로채기를 막는 보강 |

## 더 읽을거리
- [RFC 6749: The OAuth 2.0 Authorization Framework](https://datatracker.ietf.org/doc/html/rfc6749) — 역할·흐름·토큰(앞부분 직접 읽음).
- [RFC 7636: PKCE](https://datatracker.ietf.org/doc/html/rfc7636) — code_verifier·S256(직접 읽음).
