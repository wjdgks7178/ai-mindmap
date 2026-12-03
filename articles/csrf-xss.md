# CSRF와 XSS

> 이름이 비슷하지만 **공격 방식이 정반대**다. **XSS**는 사이트에 **악성 스크립트가 주입되어 사용자의 브라우저에서 실행**되는 공격이고, **CSRF**는 **로그인된 사용자의 브라우저가 속아서 위조된 요청을 보내는** 공격이다. 둘을 구분해야 방어를 제대로 고른다.

## 쉽게 말하면
XSS는 **매장 안에 가짜 직원이 들어와** 손님에게 직접 행동하는 것이고, CSRF는 **손님을 꾀어 은행에 위조 서류를 대신 내게** 만드는 것이다. 앞의 것은 "사이트 안의 침입", 뒤의 것은 "사이트 밖에서의 조종"이다.

## 자세히
(출처: OWASP CSRF Prevention Cheat Sheet, MDN CSP·쿠키 문서(앞서 열어 본 자료)와 일반 개념. 2026-12-03 확인.)
| 구분 | XSS | CSRF |
|---|---|---|
| 핵심 | 사이트가 **주입된 스크립트를 실행** | 브라우저가 **쿠키를 자동 첨부**해 위조 요청 전송 |
| 공격자의 위치 | 취약한 사이트의 페이지 안 | 다른 사이트·이메일·링크 |
| 할 수 있는 일 | 쿠키·토큰 읽기, 화면 조작, 임의 요청 | 사용자의 권한으로 **상태 변경 요청**(응답은 못 읽음) |
| 주 방어 | 입력 정제·출력 인코딩([DOMPurify](#dompurify)), [CSP](#csp), `HttpOnly` | CSRF 토큰, `SameSite`, Origin 검증, GET으로 상태 변경 금지 |
- **관계(OWASP)**: **XSS는 모든 CSRF 완화책을 무력화**할 수 있다. 스크립트가 같은 출처에서 토큰을 읽어 요청에 넣을 수 있기 때문이다. 그래서 CSRF 방어만으로는 부족하고 XSS도 막아야 한다.
- **쿠키 속성의 역할**: `HttpOnly`는 XSS로 쿠키를 훔치는 것을 막고(XSS 자체는 못 막음), `SameSite`는 교차 사이트 요청에 쿠키를 붙이지 않아 CSRF를 줄인다 → [쿠키 속성](#cookie-attributes). 어느 하나가 다른 하나를 대체하지 않는다.
- **JWT·세션 저장 위치와의 관계(일반론)**: 토큰을 `localStorage`에 두면 XSS에 취약, 쿠키에 두면 CSRF 방어가 필요하다. 설계 선택이 어떤 공격에 노출되는지를 바꾼다 → [JWT와 세션](#jwt-session).
- **AI 코드 점검 질문**: ① 사용자 입력이 HTML로 출력되는가(XSS) ② 상태 변경 요청이 쿠키 인증만으로 허용되는가(CSRF) ③ 쿠키에 `HttpOnly`·`SameSite`가 있는가.

## 그림으로 보기
```mermaid
flowchart LR
  X["XSS: 스크립트가 사이트 안에서 실행"] --> X1["쿠키·토큰 탈취 · 화면 조작"]
  C["CSRF: 외부에서 요청 위조"] --> C1["사용자 권한으로 상태 변경"]
  X -.->|"모든 CSRF 방어 무력화 가능"| C
```
```mermaid
flowchart TD
  D["방어 조합"] --> D1["XSS: 정제 · CSP · HttpOnly"]
  D --> D2["CSRF: 토큰 · SameSite · Origin"]
```

## 예시
- XSS 점검: 댓글에 `<img src=x onerror=alert(1)>`를 입력했을 때 실행되는가?
- CSRF 점검: 외부 HTML 폼으로 `POST /email/change`를 보냈을 때 쿠키만으로 처리되는가?

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [XSS](#xss) | 사이트 내부에서 악성 스크립트 실행 |
| [CSRF](#csrf) | 외부에서 사용자의 요청을 위조 |
| SSRF | **서버가** 내부 주소로 요청하게 속임 → [MCP SSRF](#mcp-ssrf) |
| [CSP](#csp) | XSS 피해 완화 |
| [쿠키 속성](#cookie-attributes) | 두 공격 모두에 부분 방어 |

## 더 읽을거리
- [OWASP — CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — CSRF 방어와 XSS와의 관계(열어서 확인).
- [MDN — Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — XSS 완화(열어서 확인).
