# 쿠키 속성 (HttpOnly·Secure·SameSite)

> 쿠키에 붙이는 보안 속성들이다. **HttpOnly**는 자바스크립트가 읽지 못하게, **Secure**는 HTTPS로만, **SameSite**는 다른 사이트에서 온 요청에 쿠키를 붙이지 않도록 해 로그인 세션 탈취와 CSRF를 줄인다.

## 쉽게 말하면
세션 쿠키는 "이 사람은 이미 로그인했음"을 알리는 **출입 팔찌**다. 팔찌에 **"직원만 만질 수 있음(HttpOnly)", "정문으로만 통용(Secure)", "우리 건물 안에서만 유효(SameSite)"** 를 새겨 두면 훔치거나 다른 건물에서 쓰기 어렵다.

## 자세히
(출처: MDN "Using HTTP cookies"를 열어 확인, 2026-12-03. 브라우저 동작은 버전에 따라 다를 수 있다.)
| 속성 | 하는 일 | 막는 것 |
|---|---|---|
| `HttpOnly` | `document.cookie`로 JS가 읽지 못함(요청에만 실림) | **XSS를 통한 쿠키 탈취**(XSS 자체는 못 막음) |
| `Secure` | HTTPS에서만 전송(localhost 예외, Safari 제외) | 암호화 안 된 연결에서의 노출 |
| `SameSite=Strict` | 같은 사이트에서 시작한 요청에만 전송 | CSRF·교차 사이트 누출(인증·장바구니 쿠키에 적합) |
| `SameSite=Lax` | 링크 클릭 같은 최상위 내비게이션에는 전송 | 폼·임베드 등 대부분의 교차 사이트 하위 요청 CSRF |
| `SameSite=None` | 모든 교차 사이트 요청에 전송, **`Secure` 필수** | 방어 없음(서드파티 임베드용) |
| `Domain` | 쿠키를 받을 호스트 지정(하위 도메인 포함). 생략하면 호스트 한정이라 더 엄격 | 의도치 않은 하위 도메인 전송 |
| `Path` | 경로 제한 | **보안 경계 아님**(정리용) |
| `Max-Age`/`Expires` | 수명(Max-Age 우선). 둘 다 없으면 세션 쿠키 | 민감 쿠키의 장기 노출 |
| `__Host-` 접두사 | `Secure`·`Domain` 없음·`Path=/`를 강제, 어기면 브라우저가 거부 | 하위 도메인 쿠키 주입·세션 고정 |
- **예**: `Set-Cookie: __Host-session=a3fWa; Max-Age=3600; Path=/; Secure; HttpOnly; SameSite=Lax`
- **주의(문서)**: 서버 코드는 접두사를 포함한 **전체 쿠키 이름**을 확인한다. `Secure`는 JS 접근(HttpOnly 없을 때)이나 클라이언트 디스크 저장은 막지 못한다. 민감 정보는 **불투명 세션 ID**를 서버에서 조회하는 방식을 쓰고, **로그인 시 세션 ID를 재발급**해 세션 고정을 막는다.
- **AI 코드 맥락(일반론)**: 생성된 로그인 코드가 JWT를 `localStorage`에 저장하는 경우가 많다 → XSS에 취약. `HttpOnly` 쿠키로 옮기는 것이 흔한 개선.

## 그림으로 보기
```mermaid
flowchart TD
  C["세션 쿠키"] --> H["HttpOnly: JS 접근 차단"]
  C --> S["Secure: HTTPS만"]
  C --> SS["SameSite: 교차 사이트 전송 제한"]
  C --> HP["__Host-: 하위 도메인 주입 차단"]
```
```mermaid
flowchart LR
  A["악성 사이트의 폼 제출"] --> R{"SameSite=Lax·Strict?"}
  R -->|"예"| N["쿠키 미전송: CSRF 실패"]
  R -->|"None"| Y["쿠키 전송: 위험"]
```

## 예시
```http
Set-Cookie: __Host-session=a3fWa; Max-Age=3600; Path=/; Secure; HttpOnly; SameSite=Lax
```
- 읽기 방지(HttpOnly), HTTPS 전용, 교차 사이트 하위 요청 제한, 1시간 수명, 하위 도메인이 덮어쓸 수 없음.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HttpOnly | JS에서 쿠키 읽기 차단 |
| Secure | 전송 채널을 HTTPS로 제한 |
| SameSite | 어느 사이트의 요청에 쿠키를 붙일지 |
| [CSP](#csp) | 페이지에서 실행되는 스크립트 자체를 제한 |
| [JWT·세션](#jwt-session) | 쿠키에 무엇을 담을지의 설계 |

## 더 읽을거리
- [MDN — Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) — 속성별 역할과 `__Host-` 접두사(열어서 확인).
