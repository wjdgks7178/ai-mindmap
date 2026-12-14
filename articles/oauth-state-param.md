# OAuth state 파라미터

> OAuth 로그인에서 인가 요청에 붙이는 `state` 값은 **내가 시작한 로그인 요청이 맞는지 확인하는 일회용 확인표**다. 요청 때 보낸 값이 응답에 그대로 돌아오는지 대조해 **CSRF(요청 위조) 공격**을 막는다.

## 쉽게 말하면
식당에서 주문할 때 번호표(state)를 받아 두고, 음식이 나올 때 "내 번호표와 같은 번호"일 때만 받는 것과 같다. 누가 몰래 다른 번호의 음식(공격자의 계정)을 내 자리에 가져다 놓아도 번호가 다르면 거절한다.

## 자세히
(RFC 6749 "The OAuth 2.0 Authorization Framework" 4.1절과 10.12절을 2026-12-14에 읽었다.)
- **정의(RFC 4.1.1)**: `state`는 요청과 콜백 사이에 클라이언트가 상태를 유지하려고 쓰는 **불투명한 값**이다. 권장(RECOMMENDED) 파라미터이며 CSRF 방지에 쓰라고(SHOULD) 한다. 인가 서버는 요청에 `state`가 있었다면 응답(4.1.2)에도 **그대로 포함해야 한다(REQUIRED)**.
- **공격 시나리오(RFC 10.12)**: CSRF는 공격자가 피해자의 브라우저가 악성 URI를 따라가게 만드는 공격이다. 클라이언트의 리다이렉트 URI에 대한 CSRF는 공격자가 자신의 **인가 코드나 액세스 토큰을 주입**하게 만들어, 클라이언트가 피해자가 아닌 **공격자의 보호 자원**에 접근하는 토큰을 쓰게 할 수 있다(예: 피해자의 은행 정보가 공격자가 통제하는 자원에 저장됨).
- **방어 요구(RFC 10.12)**: 클라이언트는 리다이렉트 URI에 **CSRF 보호를 반드시 구현해야 한다(MUST)**. 요청을 사용자 에이전트의 인증 상태에 묶는 값(예: 세션 쿠키의 해시)을 요구하고, 이 값을 `state`로 인가 서버에 전달한다(SHOULD). 인가 후 서버가 `state`를 돌려주면 클라이언트가 **자신의 인증 상태와 대조**한다. 이 값은 **추측할 수 없어야 하고(MUST)**, 사용자 에이전트의 인증 상태는 클라이언트와 사용자 에이전트만 접근 가능한 곳(동일 출처 정책으로 보호)에 보관해야 한다.
- **구현 순서(제안)**
  1. 로그인 시작 시 **무작위 값**을 생성해 세션에 저장.
  2. 인가 URL에 `state=<값>`으로 붙인다.
  3. 콜백에서 돌아온 `state`가 세션 값과 **일치하는지** 확인하고, 불일치하면 거부.
  4. 한 번 쓴 값은 폐기한다(재사용 방지).
- **PKCE와의 관계(해석)**: PKCE는 인가 코드 가로채기를 막고 `state`는 로그인 요청 위조(CSRF)를 막는다. 목적이 달라 함께 쓰는 것이 일반적이다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant B as 브라우저
  participant C as 클라이언트(내 앱)
  participant A as 인가 서버
  C->>C: 무작위 state 생성·세션 저장
  B->>A: 인가 요청 (state=xyz)
  A-->>B: 리다이렉트 (code=…&state=xyz)
  B->>C: 콜백 (code, state=xyz)
  C->>C: 저장한 state와 비교
```
```mermaid
flowchart LR
  OK["state 일치"] --> P["코드 교환 진행"]
  NG["state 불일치/없음"] --> R["요청 거부"]
```

## 예시
```python
import secrets
state = secrets.token_urlsafe(32)
session["oauth_state"] = state
url = f"{AUTH_URL}?client_id={ID}&redirect_uri={URI}&response_type=code&state={state}"
# 콜백
if request.args["state"] != session.pop("oauth_state", None):
    abort(400)
```
- 업무: AI가 만들어 준 소셜 로그인 코드에서 `state` 검증이 빠졌는지 점검한다.
- 교육 소재: "내가 시작하지 않은 로그인 요청은 받지 않는다"는 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `state` | 요청-응답을 묶어 CSRF 방지 |
| [PKCE](#pkce) | 인가 코드 가로채기 방지(코드 검증자) |
| nonce(OIDC) | ID 토큰 재전송 방지. 별개 값 |
| [CSRF](#csrf) | 공격 유형 자체 |

## 더 읽을거리
- [RFC 6749 (OAuth 2.0)](https://www.rfc-editor.org/rfc/rfc6749) — 4.1절 `state`, 10.12절 CSRF(직접 읽음).
