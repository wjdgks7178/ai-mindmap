# 동기화 토큰 패턴

> 서버가 **세션에 묶인 예측 불가능한 CSRF 토큰**을 만들어 두고, **상태를 바꾸는 요청에 일치하는 토큰이 없으면 거부**하는 방식. 상태 있는(stateful) 앱에 권장된다.

## 쉽게 말하면
은행 창구에서 서류를 낼 때, 창구에서 방금 받은 일회용 번호표를 함께 내야 처리해 주는 것이다. 남이 대신 보낸 서류에는 번호표가 없다.

## 자세히
(OWASP CSRF 방지 치트시트 직접 확인.)
- 서버가 세션과 연결된 **예측 불가능한 토큰**을 생성하고 상태 변경 요청에서 토큰이 일치하지 않으면 거부한다.
- 토큰은 **커스텀 헤더나 숨은 폼 필드**에 두고 쿠키에 두지 않으며 **URL·로그에 노출하지 않는다**.
- 먼저 **프레임워크의 기본 CSRF 보호**가 있는지 확인한다.
- 한계: **XSS가 있으면 모든 CSRF 방어가 무력화**될 수 있다([XSS가 방어를 무력화](#xss-defeats-csrf-defenses)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant B as 브라우저
  participant S as 서버
  S-->>B: 폼 + 세션 결합 CSRF 토큰
  B->>S: 상태 변경 요청 + 토큰
  S->>S: 토큰 검증 후 처리
```

## 예시
`<input type="hidden" name="csrf" value="{토큰}">`을 모든 POST 폼에 포함.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 동기화 토큰 | 서버 세션과 결합 |
| [이중 제출 쿠키](#double-submit-cookie) | 서버 상태 없이 검증 |

## 더 읽을거리
- [OWASP Cheat Sheet: CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — 직접 읽음.
