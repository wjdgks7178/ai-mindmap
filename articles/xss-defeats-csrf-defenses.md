# XSS가 CSRF 방어를 무력화

> **XSS가 있으면 모든 CSRF 완화 기법이 무력화될 수 있다.** 같은 출처에서 스크립트가 실행되면 토큰을 읽고 정상 요청처럼 보낼 수 있기 때문이다.

## 쉽게 말하면
건물 보안 카드 확인이 철저해도, 카드를 가진 내부 직원이 속아 문을 열어 주면 소용없는 것과 같다.

## 자세히
(OWASP CSRF 방지 치트시트 직접 확인.)
- 문서: "XSS는 **모든 CSRF 완화 기법**을 무력화할 수 있다!" CSRF 통제와 함께 **XSS도 반드시 막아야** 한다.
- 이유(일반 설명): XSS 스크립트는 같은 출처에서 실행되어 페이지의 토큰을 읽고 요청에 붙일 수 있다.
- 대응: 출력 인코딩, [CSP](#csp-nonce), [정제](#sanitize-last-step), `HttpOnly` 쿠키([토큰 저장 위치](#localstorage-token-risk)).

## 그림으로 보기
```mermaid
flowchart LR
  X["XSS 발생"] --> T["토큰 탈취·정상 요청 위조"]
  T --> D["CSRF 방어 무력화"]
```

## 예시
CSRF 토큰을 도입했어도 입력 정제와 CSP 없이는 안전하지 않다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CSRF 방어 | 외부 사이트의 위조 방어 |
| XSS 방어 | 내부 스크립트 실행 방어 |

## 더 읽을거리
- [OWASP Cheat Sheet: CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — 직접 읽음.
