# OpenID Connect (OIDC)

> OAuth 2.0 위에 **"이 사용자가 누구인가"를 확인하는 인증(identity) 계층**을 얹은 표준이다. 앱은 로그인 결과를 **ID 토큰(JWT)** 으로 받아 사용자 신원을 검증한다. "구글로 로그인" 같은 소셜 로그인과 사내 SSO의 기반이다.

## 쉽게 말하면
OAuth가 "이 열쇠로 이 방에 들어가도 된다"는 **출입 허가증**이라면, OIDC는 거기에 **신분증**을 붙인 것이다. 앱은 허가증만이 아니라 "발급 기관이 확인한 이 사람은 누구"라는 증명서를 받는다.

## 자세히
(출처: OpenID Connect Core 1.0 사양을 열어 확인, 2026-12-03. 문서 중 앞부분 약 1/3만 읽었다.)
- **OAuth와의 차이**: OAuth 2.0 자체는 **인증 결과를 전달하지 못한다**. OIDC가 그 간극을 메운다. 클라이언트는 인가 요청에 **`openid` 스코프**를 넣어 인증을 요청한다. 서버는 OpenID Provider(OP), 클라이언트는 Relying Party(RP)라 부른다.
- **ID 토큰**: 인증 사건에 대한 클레임을 담은 **JWT**. 필수 클레임: `iss`(발급자), `sub`(사용자 식별자), `aud`(클라이언트 `client_id`를 포함해야 함), `exp`(만료), `iat`(발급 시각). `nonce`는 토큰을 클라이언트 세션에 묶어 **재생 공격을 막고**, RP가 요청의 값과 일치하는지 확인한다. 선택 클레임: `auth_time`, `acr`, `amr`, `azp` 등. 반드시 **서명**되며 암호화될 수도 있다.
- **UserInfo 엔드포인트**: 액세스 토큰을 제시하면 사용자 클레임(프로필 등)을 돌려주는 보호된 리소스.
- **인가 코드 흐름 단계**: ① RP가 `openid` 스코프 등으로 인증 요청 생성 ② OP의 인가 엔드포인트로 전송 ③ OP가 사용자 인증 ④ 동의 획득 ⑤ 인가 코드와 함께 RP로 리다이렉트 ⑥ RP가 토큰 엔드포인트에서 코드 교환 ⑦ **ID 토큰과 액세스 토큰** 수신 ⑧ RP가 ID 토큰을 **검증**하고 `sub`를 읽는다. Implicit·Hybrid 흐름도 있다.
- **구현 시 주의(일반론)**: ID 토큰의 서명, `iss`, `aud`, `exp`, `nonce`를 모두 검증한다. 사용자의 안정적 식별자는 이메일이 아니라 `sub`다. 공개 클라이언트는 [PKCE](#pkce)를 함께 쓴다.
- **AI 앱 맥락(일반론)**: 바이브코딩 앱에 소셜 로그인을 붙일 때 라이브러리·BaaS가 OIDC를 대신 처리하는 경우가 많으니, 검증 항목이 켜져 있는지 확인한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant RP as 내 앱 RP
  participant OP as 로그인 제공자 OP
  RP->>OP: 인증 요청 scope=openid
  OP->>U: 로그인·동의
  OP-->>RP: 인가 코드
  RP->>OP: 코드 교환
  OP-->>RP: ID 토큰 + 액세스 토큰
  RP->>RP: ID 토큰 검증 후 sub로 사용자 식별
```
```mermaid
flowchart LR
  OA["OAuth 2.0: 접근 허가"] --> OI["+ OIDC: 신원 확인<br/>ID 토큰"]
```

## 예시
ID 토큰 페이로드 예(개념):
```json
{"iss":"https://accounts.example.com","sub":"248289761001","aud":"my-client-id","exp":1768000000,"iat":1767996400,"nonce":"n-0S6_WzA2Mj"}
```
점검: `aud`가 내 client_id인가, `exp`가 지나지 않았나, `nonce`가 요청과 같은가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OAuth 2.0 | 인가(권한 위임) |
| OIDC | OAuth 위의 인증(신원) |
| ID 토큰 | 로그인 사건을 증명하는 JWT |
| 액세스 토큰 | API 접근용(내용을 RP가 해석할 필요 없음) |
| [PKCE](#pkce) | 인가 코드 가로채기 방어 |

## 더 읽을거리
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — ID 토큰 클레임과 인가 코드 흐름(앞부분 열어서 확인).
