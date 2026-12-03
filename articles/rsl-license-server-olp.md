# RSL 라이선스 서버(OLP)

> **OLP(Open License Protocol)**는 RSL의 선택 확장으로, 게시자가 운영하는 **라이선스 서버**가 크롤러에게 인증·과금을 거쳐 "라이선스 토큰"을 발급하고 그 토큰이 유효한지 확인해 주는 규약이다. OAuth 2.0 위에 만들어졌다.

## 쉽게 말하면
놀이공원 매표소다. 입구(콘텐츠)에 "입장권이 필요합니다"라고 붙어 있고(RSL), 매표소(라이선스 서버)에서 신분을 확인하고 요금을 받아 팔찌(토큰)를 준다. 놀이기구마다 직원이 팔찌가 유효한지 확인한다(introspect).

## 자세히
(공식 OLP 문서 rslstandard.org/api를 직접 읽음. 구현체마다 차이가 있다는 보고가 있어 문서의 불일치를 함께 적는다.)
- **위치**: RSL XML의 `<content server="...">`가 라이선스 서버의 기본 URL이다(`/rsl` 사양).
- **인증**: 라이선스 서버 운영자가 발급한 `client_id`·`client_secret`을 `Authorization: Basic base64(client_id:client_secret)`로 보낸다. 실패 오류는 RFC 6749 5.2절 형식.
- **`POST /token` (라이선스 획득)**: `grant_type=client_credentials`, `license`(URL 인코딩한 `<license>` XML), `resource`(자산 URL, 게시자 RSL의 `<content url>`과 일치하거나 그 하위)를 보낸다. 응답은 `access_token`, `token_type`(항상 `License`), `expires_in`(초, **0이면 만료 없음**). 오류는 HTTP 400의 `invalid_request`·`invalid_client`·`unauthorized_client`·`invalid_license`·`invalid_resource`·`unsupported_grant_type`·`server_error`.
- **`POST /introspect` (접근 확인)**: RFC 7662 확장. `token`과 `resource`를 보내면 `active`, `license`, `resource`, `permitted`(이 자산에 허용되는가), `reason`(불허 이유)이 돌아온다. 만료·무효 토큰은 `{"active": false}`.
- **`GET /key` (암호화 키)**: 암호화된 미디어(EMS) 파일용 대칭 JWK(`kty: oct`, `alg: A256GCM` 등)와 선택적 IV를 준다. 유효한 라이선스 토큰을 가진 클라이언트만 키를 받는다.
- **문서의 불일치(직접 확인)**: `/introspect`의 `token_type`이 표에는 `License`, 예시에는 `rsl`. `/key`는 GET인데 예시는 JSON 본문. 에러 표에 없는 `access_denied`가 예시에 등장. 또 WordPress 플러그인 등 구현체 이슈(검색에서 확인한 GitHub issue #20·#22, 직접 열어 보지는 않음)는 `/introspect`가 `resource`를 무시한다거나 `/key`가 미구현이라고 보고한다. 구현마다 완성도가 달라 **호환성 검증이 필요**하다.
- **보안(RSL 사양)**: 라이선스 서버·자원 서버는 토큰 발급·인정 전에 클라이언트를 인증해야 하고, 토큰 엔드포인트는 속도 제한을 적용하라고 권고한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as AI 크롤러
  participant L as 라이선스 서버
  participant S as 콘텐츠 서버
  C->>L: POST /token (Basic 인증 + license + resource)
  L-->>C: access_token (token_type=License)
  C->>S: 요청 + 라이선스 토큰
  S->>L: POST /introspect (token, resource)
  L-->>S: active · permitted
  S-->>C: 200 콘텐츠
```
```mermaid
flowchart LR
  T["/token<br/>토큰 발급"] --> I["/introspect<br/>유효성 확인"]
  T --> K["/key<br/>암호화 키(EMS)"]
```

## 예시
```http
POST /token
Authorization: Basic base64(client_id:client_secret)
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials&license=%3Clicense%3E...%3C%2Flicense%3E&resource=https%3A%2F%2Fexample.com%2Farticle%2F123
```
- 업무 장면: 뉴스 사이트가 크롤링마다 과금하려고 라이선스 서버를 두고, 크롤러가 `/token`에서 요금 조건에 동의한 토큰을 받아 와야만 기사를 가져가게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OLP | 토큰 발급·검증 규약(RSL 확장) |
| [RSL XML 요소](#rsl-xml-elements) | 조건을 적는 문서 |
| [HTTP 402](#http-402-payment-required) | "결제 필요" 응답 코드. OLP 흐름의 신호로 쓰임 |
| [집행의 한계](#rsl-enforcement-gap) | 토큰 없이 접근하는 크롤러를 막는 문제 |

## 더 읽을거리
- [Open License Protocol (RSL)](https://rslstandard.org/api) — 엔드포인트·필드·불일치(직접 읽음).
- [RSL 1.0 Specification](https://rslstandard.org/rsl) — `server` 속성·보안 요건(직접 읽음).
