# PKCE plain 다운그레이드

> PKCE의 `code_challenge_method`를 **S256 대신 `plain`으로 낮추는 것**. plain은 challenge가 verifier와 같아서 요청을 엿본 공격자가 그대로 코드를 교환할 수 있으므로, S256이 가능하면 절대 plain으로 내려가면 안 된다.

## 쉽게 말하면
금고 번호를 알려 줄 때 "번호의 지문(해시)"만 건네면 지문을 보고는 번호를 알 수 없다. 그런데 `plain`은 **번호 자체를 건네는 것**과 같다. 전달 통로를 누가 엿볼 수 있다면 의미가 없다.

## 자세히
(RFC 7636, 직접 읽음)
- **PKCE 목적**: 공개 클라이언트(모바일 앱 등)에서 같은 커스텀 URI 스킴을 등록한 악성 앱이 **인가 코드를 가로채** 토큰으로 바꾸는 공격 방어.
- **두 방식**
  - **S256**: `code_challenge = BASE64URL(SHA256(ASCII(code_verifier)))`. 클라이언트는 가능하면 반드시 사용해야 하고, 서버는 반드시 지원해야 한다.
  - **plain**: `code_challenge = code_verifier`. 레거시·제약 환경 전용.
- **공격 모델 차이**: S256에서는 공격자가 **코드와 challenge를 봐도** verifier를 모르고 해시를 되돌릴 수 없어 코드를 교환하지 못한다(인가 요청을 관찰해도 마찬가지). plain에서는 **인가 요청을 관찰한 공격자가 verifier를 그대로 보게 되어** 코드를 교환할 수 있다. plain은 공격자가 인가 **응답**만 볼 수 있는 경우만 완화한다.
- **다운그레이드 금지 규칙**: `code_challenge_method`를 생략하면 기본값이 **plain**이라는 점이 함정이다. 그리고 클라이언트는 **S256이 실패했다고 plain으로 되돌아가면 안 된다**(중간자가 S256을 거부하게 만들어 낮추는 공격 방지).
- **검증**: 서버는 코드와 함께 challenge·method를 저장하고 토큰 엔드포인트에서 받은 verifier를 변환해 비교한다. 불일치는 `invalid_grant`, PKCE 필수인데 challenge가 없으면 인가 엔드포인트에서 `invalid_request`.
- **직접 확인**: RFC 부록 예시 verifier(43자, 규정 범위 43~128자)의 S256 challenge는 `E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM`.
- 실무 요령(해석): 인가 서버는 plain을 아예 **비활성화**하고, 클라이언트 라이브러리는 method를 항상 명시한다.

## 그림으로 보기
```mermaid
flowchart LR
    V["code_verifier 비밀"] -->|"S256: SHA-256"| C["code_challenge 공개"]
    V -->|"plain: 그대로"| P["challenge = verifier 노출"]
```
```mermaid
flowchart TD
    A["S256 시도"] --> B{"서버가 거부?"}
    B -->|"예"| X["plain으로 내려가면 안 됨: 오류로 중단"]
    B -->|"아니오"| OK["정상 진행"]
```

## 예시
- 인가 요청: `...&code_challenge=E9Melho...&code_challenge_method=S256`
- 서버 설정 점검: `code_challenge_methods_supported`에 `plain`이 들어 있다면 제거 대상이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [PKCE](#pkce) | 전체 보강 메커니즘 |
| S256 | 해시로 verifier를 숨김 |
| plain | verifier 노출. 요청 관찰 공격에 무방비 |
| [state 파라미터](#oauth-state-param) | CSRF 방지. PKCE는 코드 가로채기 방지 |

## 더 읽을거리
- [RFC 7636: PKCE](https://datatracker.ietf.org/doc/html/rfc7636) — 방식·공격 모델·검증(직접 읽음).
