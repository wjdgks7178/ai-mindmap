# PKCE

> OAuth 2.0 인가 코드 흐름에서 **로그인 요청 때 만든 비밀값(code verifier)을 토큰 교환 때 증명**하게 해, 인가 코드를 중간에서 가로채도 쓸 수 없게 하는 방어 기술이다(RFC 7636, "픽시"로 읽음).

## 쉽게 말하면
택배 수령 때 **주문할 때 만든 비밀 번호**를 말해야 물건을 주는 방식이다. 택배 송장(인가 코드)을 누가 훔쳐도 비밀 번호를 모르면 물건을 받지 못한다. 처음 요청엔 번호의 **지문(해시)** 만 보내서 번호 자체는 노출되지 않는다.

## 자세히
(출처: IETF RFC 7636을 열어 확인, 2026-12-03. 최신 OAuth 권고에서는 공개 클라이언트 외에도 PKCE를 널리 권장하는 흐름이지만 이 글에서는 RFC 본문만 근거로 썼다.)
- **막으려는 공격**: **인가 코드 가로채기**. 모바일·데스크톱 같은 **공개 클라이언트**(비밀을 안전히 보관 못 함)에서, 악성 앱이 같은 커스텀 URI 스킴을 등록해 인가 코드를 가로채고 토큰으로 바꾸는 공격.
- **구성 요소**
  - **code_verifier**: 요청마다 만드는 **고엔트로피 난수** 문자열, 43~128자의 허용 문자. RFC는 32바이트 난수를 base64url로 인코딩한 43자를 권장.
  - **code_challenge**: verifier에서 유도. **S256(권장)** = `BASE64URL(SHA256(verifier))`. `plain`은 challenge가 verifier와 같고, S256을 지원 못 하는 클라이언트용이며 요청이 관찰되면 보호가 없다.
- **흐름**
  1. 클라이언트가 인가 요청에 `code_challenge`·`code_challenge_method`를 보낸다.
  2. 서버가 인가 코드를 주면서 challenge를 코드에 묶어 둔다.
  3. 클라이언트가 토큰 엔드포인트에 **코드 + code_verifier**를 보낸다.
  4. 서버가 verifier로 challenge를 다시 계산해 비교, 불일치면 `invalid_grant`.
- **핵심 규칙**: 서버는 S256 지원이 필수, 클라이언트는 S256을 시도한 뒤 plain으로 **다운그레이드하면 안 된다**. PKCE를 요구하는 서버에서 challenge가 없으면 `invalid_request`. verifier에는 이미 충분한 엔트로피가 있어 솔트는 필요 없다.
- **교육 포인트**: "비밀을 처음부터 보내지 않고 해시만 보냈다가 나중에 원본으로 증명한다"는 구조는 [OIDC](#oidc), [OAuth/SSO](#oauth-sso) 학습의 핵심 개념.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 앱 as 클라이언트
  participant AS as 인가 서버
  앱->>앱: code_verifier 생성
  앱->>AS: 인가 요청 + code_challenge(해시)
  AS-->>앱: 인가 코드
  앱->>AS: 코드 + code_verifier
  AS->>AS: 해시 재계산·비교
  AS-->>앱: 토큰 발급 (불일치면 invalid_grant)
```
```mermaid
flowchart LR
  A["공격자: 인가 코드 가로챔"] --> B["verifier 모름"]
  B --> X["토큰 교환 실패"]
```

## 예시
```python
import os, base64, hashlib
verifier = base64.urlsafe_b64encode(os.urandom(32)).rstrip(b"=").decode()   # 43자
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
# 인가 요청: code_challenge=challenge&code_challenge_method=S256
# 토큰 요청: code=...&code_verifier=verifier
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PKCE | 인가 코드 가로채기 방어(verifier·challenge) |
| client secret | 서버 측 앱의 비밀. 공개 클라이언트는 보관 불가 |
| state 파라미터 | CSRF 방어(요청·응답 연결) |
| [OAuth·SSO](#oauth-sso) | PKCE가 쓰이는 인가 프레임워크 |
| [OpenID Connect](#oidc) | OAuth 위의 인증 계층 |

## 더 읽을거리
- [RFC 7636 — PKCE](https://datatracker.ietf.org/doc/html/rfc7636) — verifier·challenge와 흐름(열어서 확인).
