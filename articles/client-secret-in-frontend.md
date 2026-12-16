# 프런트엔드에 박힌 client_secret

> 브라우저·모바일 앱 코드에 OAuth **client_secret**을 넣으면, 코드를 열어 보는 누구나 꺼낼 수 있어 **비밀이 아니다.** 이런 앱은 "공개 클라이언트"로 분류되고 비밀 대신 PKCE를 쓴다.

## 쉽게 말하면
비밀번호를 쪽지에 적어 현관 유리문에 붙여 놓은 것과 같다. 앱 코드는 사용자 기기에 내려가므로 거기에 둔 비밀은 모두에게 공개된 셈이다.

## 자세히
- **OAuth 2.0(RFC 6749 §2.1, oauth.net 요약)**: **기밀 클라이언트(confidential)**는 등록된 client secret을 보호해 자신을 인증할 수 있는 앱(서버 측). **공개 클라이언트(public)**는 비밀을 안전하게 보관하지 못하며 예가 브라우저 기반·모바일 앱. "공개 클라이언트는 등록된 client secret을 쓸 수 없다." 사용자 기기·브라우저에서 도는 코드는 검사될 수 있어 거기 저장한 비밀은 비밀이 아니다.
- **대안: PKCE**(oauth.net/2/pkce): 인가 코드 흐름의 확장. 클라이언트가 무작위 **code_verifier**를 만들고 그 파생값 **code_challenge**를 인가 요청에 보낸 뒤, 토큰 교환 때 원래 verifier를 보낸다. 흐름을 시작한 클라이언트만 완료할 수 있어 코드 가로채기·CSRF를 막는다. 원래 모바일·네이티브 앱을 위해 만들어졌으나 **모든 OAuth 클라이언트에 권장**된다. 단 PKCE는 클라이언트 인증이 아니므로 client secret의 대체재가 아니라 별도 보호 층이다.
- **점검법(제안)**: ① 번들 JS·앱 패키지에서 `client_secret` 문자열 검색 ② 환경 변수 접두사 확인(`NEXT_PUBLIC_`/`VITE_` 등은 브라우저에 공개, [환경 오염](#environment-poisoning)) ③ 비밀이 필요한 호출은 **백엔드가 대신** 하도록 이동 ④ 이미 노출됐으면 **즉시 폐기·재발급**.
- 바이브코딩 주의: AI가 예제 코드를 만들며 프런트에 secret을 넣는 일이 흔하다. 생성 코드의 키·비밀 위치를 점검하는 습관이 필요하다(일반 경고).

## 그림으로 보기
```mermaid
flowchart TD
  A["프런트엔드 코드에 client_secret"] --> B["번들·앱 분석으로 추출"]
  B --> C["공격자가 앱 사칭"]
```
```mermaid
flowchart LR
  P["공개 클라이언트<br/>브라우저·모바일"] --> K["PKCE 사용"]
  S["기밀 클라이언트<br/>서버"] --> M["client_secret 사용"]
```

## 예시
- 점검 명령(제안): 빌드 산출물에서 `grep -r "client_secret" dist/` — 나오면 노출.
- 교육 활용: "프런트에 둔 비밀 = 공개"를 소스 보기로 직접 확인하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 공개 클라이언트 | 비밀 보관 불가(브라우저·모바일) |
| 기밀 클라이언트 | 서버에서 비밀 보호 |
| PKCE | 코드 가로채기 방지. 클라이언트 인증 아님 |
| [환경 오염](#environment-poisoning) | 서버 비밀이 클라이언트로 새는 사고 |

## 더 읽을거리
- [OAuth 2.0 Client Types (oauth.net)](https://oauth.net/2/client-types/) — 기밀·공개 클라이언트.
- [PKCE (oauth.net)](https://oauth.net/2/pkce/) — code_verifier·code_challenge.
