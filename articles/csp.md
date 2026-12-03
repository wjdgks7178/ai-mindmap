# CSP (콘텐츠 보안 정책)

> 웹사이트가 브라우저에게 **"이 페이지에서는 이런 출처의 스크립트·이미지·프레임만 허용한다"** 고 알려 주는 규칙이다. 주된 목적은 **XSS(교차 사이트 스크립팅) 피해를 줄이는 것**이며, 입력 정제를 대체하는 것이 아니라 **다중 방어의 한 겹**이다.

## 쉽게 말하면
건물 출입 관리 규칙이다. 누가 로비에 가짜 직원(주입된 스크립트)을 들여보내려 해도, 출입증(nonce)이 없으면 문이 열리지 않는다. 입구 경비(입력 정제)가 뚫려도 안쪽 문(CSP)이 한 번 더 막는다.

## 자세히
(출처: MDN "Content Security Policy (CSP)"를 열어 확인, 2026-12-03. 브라우저 지원·지시어는 바뀔 수 있다.)
- **전달 방법**: 모든 응답에 HTTP 헤더 `Content-Security-Policy`(권장). 정적·클라이언트 렌더링 앱은 `<meta http-equiv>`도 가능하지만 일부 기능이 빠진다. 정책은 세미콜론으로 구분한 **지시어(directive)** 의 모음: `default-src 'self'; img-src 'self' example.com`.
- **핵심 지시어**: `default-src`(기본 대체), `script-src`(JS 출처), `style-src`·`img-src`, `object-src 'none'`(object·embed 차단), `base-uri 'none'`, `frame-ancestors`(누가 이 페이지를 임베드할 수 있나 — 클릭재킹 방어, `'none'`이 가장 엄격), `upgrade-insecure-requests`, `report-to`(위반 보고).
- **기본 차단 대상**: `script-src`나 `default-src`가 있으면 **인라인 `<script>`, `onclick` 같은 인라인 핸들러, `javascript:` URL, `eval()`·`new Function()`** 이 막힌다. `'unsafe-inline'`·`'unsafe-eval'`은 피한다.
- **엄격한 CSP(strict CSP)**: 도메인 허용 목록 방식은 만들기 어렵고 안전하지 않은 호스트를 허용하기 쉽다. 대신 **nonce 또는 해시**를 쓴다.
  - **nonce**: 응답마다 서버가 만든 **예측 불가한 난수**를 헤더와 허용할 `<script nonce="...">`에 넣는다. 주입된 스크립트는 nonce를 몰라 차단된다.
  - **해시**: 스크립트의 SHA-256/384/512를 `script-src`에 넣는다. 정적 사이트에 적합하나 스크립트를 바꿀 때마다 갱신.
  - `'strict-dynamic'`: 유효한 nonce·해시를 가진 스크립트가 로드하는 다른 스크립트를 허용(서드파티 사용이 쉬워지지만 신뢰한 스크립트가 공격자 입력으로 스크립트를 만들면 막지 못함).
- **도입 순서**: `Content-Security-Policy-Report-Only`로 **차단 없이 위반만 보고**받아 확인한 뒤 강제한다.
- **예시 기본 정책(MDN)**: `default-src 'self'; script-src 'nonce-{RANDOM}' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; upgrade-insecure-requests; report-to csp-endpoint`.
- **AI 코드 맥락(일반론)**: AI가 만든 페이지는 인라인 스크립트·`eval`·외부 CDN을 섞어 쓰는 일이 많아 엄격한 CSP를 켜면 바로 깨진다. Report-Only로 먼저 보고 리팩터링한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["서버: CSP 헤더 + nonce"] --> B["브라우저"]
  B --> A["nonce 일치 스크립트 실행"]
  B --> X["주입된 스크립트 차단"]
```
```mermaid
flowchart TD
  D["다중 방어"] --> D1["입력 정제·출력 인코딩"]
  D --> D2["CSP"]
  D --> D3["HttpOnly 쿠키"]
```

## 예시
```http
Content-Security-Policy: script-src 'nonce-R4nd0m' 'strict-dynamic'; object-src 'none'; base-uri 'none'
```
```html
<script nonce="R4nd0m">init()</script>
```
교육 활동: `Content-Security-Policy-Report-Only`를 켜고 페이지의 인라인 스크립트가 보고되는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CSP | 브라우저가 로드·실행을 제한하는 방어 층 |
| 입력 정제 | 입력 자체를 안전하게 처리(대체 불가) |
| [XSS](#xss) | CSP가 완화하려는 공격 |
| [HTML 정제(DOMPurify)](#dompurify) | 신뢰할 수 없는 HTML을 안전하게 정리 |
| X-Frame-Options | `frame-ancestors`가 대체하는 구식 헤더 |

## 더 읽을거리
- [MDN — Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — 지시어, nonce·해시, strict-dynamic, Report-Only(열어서 확인).
