# localStorage 토큰 위험

> `localStorage`는 **같은 출처의 모든 스크립트가 읽을 수 있어** XSS 취약점이 있으면 토큰이 탈취된다. 세션에는 `HttpOnly` 쿠키를 권한다.

## 쉽게 말하면
열쇠를 문 앞 화분 밑(누구나 볼 수 있는 곳)에 둘지, 경비실 금고(JS 접근 불가)에 둘지의 차이다.

## 자세히
(MDN 쿠키 문서 직접 확인. 문서가 두 방식을 직접 비교하지는 않으며, 문서의 가이드에서 도출한 설명이다.)
- **`HttpOnly` 쿠키**는 JavaScript가 읽을 수 없어 XSS 페이로드가 **읽거나 유출할 수 없다**. 대신 브라우저가 자동 첨부해 CSRF에 노출되므로 `SameSite`와 CSRF 토큰으로 완화한다.
- **localStorage/sessionStorage**는 출처의 모든 스크립트가 읽을 수 있다. Web Storage API는 서버로 데이터를 자동 전송하지 않아 헤더에 직접 붙여야 하며, 자동 CSRF는 피하지만 위험이 XSS로 옮겨 간다.
- 문서 권고: Storage API는 일반 클라이언트 데이터에 "권장", **자격 증명에는 비권장**. 세션 데이터는 `HttpOnly` 쿠키와 불투명 세션 ID를 쓴다.
- 실무: 세션 토큰은 `__Host-` 쿠키(`Secure; HttpOnly; SameSite=Lax`), 장기 토큰을 localStorage에 두지 말 것.

## 그림으로 보기
```mermaid
flowchart TD
  X["XSS 취약점"] --> L["localStorage 토큰 읽힘"]
  X --> H["HttpOnly 쿠키는 읽을 수 없음"]
```

## 예시
SPA의 JWT를 localStorage에 저장하던 구조를 서버 세션 쿠키로 바꾸는 점검 항목.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| localStorage | JS 접근 가능, XSS에 취약 |
| HttpOnly 쿠키 | JS 접근 불가, CSRF 대책 필요 |

## 더 읽을거리
- [MDN: Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) — 직접 읽음.
