# 사전 요청(OPTIONS)

> 사전 요청(preflight)은 교차 출처 요청이 "단순"하지 않을 때 브라우저가 **본 요청 전에 `OPTIONS` 요청을 먼저 보내 서버의 허락을 확인**하는 절차다. JSON 본문이나 커스텀 헤더, `PUT`·`DELETE` 같은 메서드가 대표적 계기다.

## 쉽게 말하면
낯선 건물에 큰 짐을 들고 들어가기 전에 안내 데스크에 "이 짐을 들고 들어가도 되나요?"라고 먼저 묻는 것과 같다. 허락(응답 헤더)을 받아야 실제로 짐(본 요청)을 들고 들어간다.

## 자세히
MDN의 CORS 가이드를 직접 열어 확인했다.
- **사전 요청이 일어나는 조건**: 요청이 아래 "단순 요청" 조건을 **모두** 만족하지 않으면 발생한다.
  - 메서드가 `GET`, `HEAD`, `POST` 중 하나(`PUT`·`DELETE`·`PATCH`는 사전 요청).
  - 헤더가 CORS 안전 목록(`Accept`, `Accept-Language`, `Content-Language`, `Content-Type`, 단일 범위 `Range`)뿐. **커스텀 헤더**(예: `X-PINGOTHER`)는 사전 요청.
  - `Content-Type`이 `application/x-www-form-urlencoded`, `multipart/form-data`, `text/plain` 중 하나. **`application/json`은 사전 요청을 일으킨다.**
  - XHR 업로드 이벤트 리스너나 `ReadableStream` 본문이 없음.
  - `Authorization` 헤더가 있는 요청도 사전 요청을 일으킨다.
- **브라우저가 보내는 OPTIONS 헤더**: `Origin`, `Access-Control-Request-Method`(본 요청 메서드), `Access-Control-Request-Headers`(본 요청 헤더 목록). 본 요청에는 `Access-Control-Request-*`가 없다.
- **서버의 응답 헤더**: `Access-Control-Allow-Origin`(허용 출처 또는 인증 없는 요청이면 `*`), `Access-Control-Allow-Methods`, `Access-Control-Allow-Headers`, `Access-Control-Max-Age`(사전 요청 결과를 캐시하는 초, 기본 5초이며 브라우저별 상한이 있음).
- **자격 증명(쿠키 등)**: 사전 요청에는 자격 증명이 포함되지 않는다. 본 요청에 쿠키를 보내려면 응답에 `Access-Control-Allow-Credentials: true`가 필요하고, 이때 `Allow-Origin`·`Allow-Headers`·`Allow-Methods`에 `*`를 쓸 수 없고 명시 값이어야 한다. 클라이언트는 `credentials: "include"`로 동의한다.
- **오류 확인**: CORS 오류는 자바스크립트에 상세가 노출되지 않으며 브라우저 콘솔에서 확인한다.
- **AI 웹앱에서**: JSON 본문으로 `fetch`를 호출하거나 `Authorization` 헤더를 붙이면 거의 항상 사전 요청이 먼저 나간다. 서버가 `OPTIONS`에 `204`와 위 헤더를 돌려주지 않으면 "CORS 오류"가 난다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant B as 브라우저
  participant S as 서버
  B->>S: OPTIONS (Origin, Request-Method, Request-Headers)
  S-->>B: 204 + Allow-Origin/Methods/Headers/Max-Age
  B->>S: 본 요청 (POST application/json)
  S-->>B: 응답
```
```mermaid
flowchart TD
  R["교차 출처 요청"] --> Q{"단순 요청?"}
  Q -->|"예"| D["바로 전송"]
  Q -->|"아니오: JSON·커스텀 헤더·PUT"| P["사전 요청 OPTIONS"]
  P --> OK{"서버 허용?"}
  OK -->|"예"| D
  OK -->|"아니오"| E["CORS 오류"]
```

## 예시
```js
fetch("https://bar.other/doc", {
  method: "POST", mode: "cors",
  headers: { "Content-Type": "application/json", "X-Token": "abc" }, // 사전 요청 발생
  body: JSON.stringify({ q: "hi" })
});
```
- 서버 응답 예: `HTTP/1.1 204` + `Access-Control-Allow-Origin: https://foo.example` + `Access-Control-Allow-Methods: POST, GET, OPTIONS` + `Access-Control-Allow-Headers: Content-Type, X-Token` + `Access-Control-Max-Age: 86400`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사전 요청(OPTIONS) | 본 요청 전 허락 확인 |
| 단순 요청 | 사전 요청 없이 바로 전송 |
| `Access-Control-Max-Age` | 사전 요청 결과의 캐시 시간 |
| [동일 출처 정책](#same-origin-policy) | 사전 요청이 필요한 배경이 되는 기본 규칙 |

## 더 읽을거리
- [Cross-Origin Resource Sharing (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) — 사전 요청과 자격 증명.
- [Same-origin policy (MDN)](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy) — 출처의 정의.
