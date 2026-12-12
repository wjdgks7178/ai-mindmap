# 엄격 CSP (nonce·해시)

> 엄격 CSP(strict CSP)는 **스크립트가 어디서 왔는지(허용 목록)가 아니라, 비밀 nonce나 알려진 해시를 달고 있는지로 실행 여부를 정하는 콘텐츠 보안 정책**이다. 허용 목록 방식의 우회 문제를 피한다.

## 쉽게 말하면
허용 목록은 "이 건물(도메인) 출신이면 통과"라는 출입증이다. 건물에 나쁜 사람이 섞여 있으면 뚫린다. nonce 방식은 **매번 새로 발급하는 일회용 비밀번호**를 아는 스크립트만 통과시킨다.

## 자세히
(MDN "Content Security Policy" 가이드 직접 읽음, 2026-12-12.)
- **허용 목록 CSP**: `script-src 'self' cdn.example.com`. 문제: 허용된 도메인에 JSONP·사용자 업로드·구버전 라이브러리가 있으면 우회 가능, 유지보수 어려움(Google Analytics 하나로 **187개** 도메인을 추가해야 했다는 사례).
- **nonce 방식**: 서버가 **응답마다 새로, 예측 불가능한** nonce를 만들어 헤더 `script-src 'nonce-값'`과 자기 `<script nonce="값">`에 넣는다. 재사용되면 공격자가 쓸 수 있다. 정적 HTML만 서빙하는 구조에는 부적합(템플릿 필요). 모든 `<script>`가 아니라 **내가 템플릿에서 만든 태그에만** 넣는다.
- **해시 방식**: `script-src 'sha256-해시'`. 외부 스크립트는 `integrity` 속성([SRI](#subresource-integrity))도 필요. 정적 페이지에 적합하나 스크립트 변경 때마다 해시 재계산·재배포.
- **`'strict-dynamic'`**: nonce·해시를 가진 신뢰 스크립트가 로드하는 스크립트까지 신뢰를 전파. 대가는 약화 — 신뢰 스크립트가 공격자 입력으로 `<script>`를 만들면 막지 못한다.
- **지침**: 동적 HTML엔 nonce, 정적·고정 스크립트엔 해시. 모든 엄격 정책에 `object-src 'none'`, `base-uri 'none'`. `'unsafe-inline'`·`'unsafe-eval'` 피하기(nonce/해시가 있으면 브라우저가 `'unsafe-inline'`은 무시하나 `'unsafe-eval'`은 유효). 인라인 핸들러는 `addEventListener`로 교체. CSP는 **심층 방어**이며 입력 정제를 대체하지 않는다. `Content-Security-Policy-Report-Only`로 먼저 배포하고, 클릭재킹 방지용 `frame-ancestors 'none'`.
- AI 채팅 UI에서 모델이 만든 HTML·마크다운이 렌더링될 때의 XSS·유출 완화에 쓰인다([EchoLeak의 CSP 허용 프록시 악용](#reference-style-markdown) 참고).

## 그림으로 보기
```mermaid
flowchart LR
  S["서버: 응답마다 새 nonce"] --> H["헤더 script-src 'nonce-값'"]
  S --> T["내 script 태그에 nonce=값"]
  H --> B["브라우저: nonce 일치 스크립트만 실행"]
  T --> B
  X["주입된 스크립트: nonce 모름"] --> N["차단"]
```
```mermaid
flowchart TD
  A["허용 목록: 도메인 신뢰 → 우회 가능"] --> B["엄격 CSP: nonce/해시 신뢰"]
```

## 예시
```http
Content-Security-Policy: script-src 'nonce-R4nd0m'; object-src 'none'; base-uri 'none'
```
```html
<script nonce="R4nd0m" src="/main.js"></script>
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| nonce | 응답마다 새 일회용 토큰 |
| 해시 | 스크립트 내용의 지문(정적에 적합) |
| 허용 목록 | 도메인 기준(우회 위험) |
| [SRI](#subresource-integrity) | 파일 내용 검증(해시 로딩) |

## 더 읽을거리
- [Content Security Policy — MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — strict CSP 대 허용 목록, 직접 읽음.
