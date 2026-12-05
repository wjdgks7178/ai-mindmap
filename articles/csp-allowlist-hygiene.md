# CSP 허용 목록 관리

> CSP(콘텐츠 보안 정책)의 허용 목록(allowlist)은 **믿는 도메인을 나열**하는 방식인데, 목록이 넓거나 낡으면 그 안의 *엉뚱한 기능*(프록시·오픈 리다이렉트 등)이 우회로가 된다. 그래서 목록은 최소로 유지하고 정기적으로 정리해야 한다.

## 쉽게 말하면
건물 출입증 명단에 "A사 직원 전원"을 올려 두었다고 하자. A사가 퇴사자 관리를 못 하거나, A사 로비에 "누구든 다른 층 문을 대신 열어 주는" 직원이 있으면 명단은 그대로 뚫린다. 명단이 길수록 관리가 어렵고 구멍이 생긴다.

## 자세히
(출처: MDN CSP 가이드와 OWASP CSP Cheat Sheet를 열어 확인, 2026-12-05.)
- **지시어**: `default-src`는 따로 지정하지 않은 모든 자원의 기본값, `img-src`는 이미지만 제어한다. 예: `default-src 'self'; img-src 'self' example.com`. OWASP는 `default-src 'none'`으로 시작해 필요한 것만 여는 강화형도 보여 준다.
- **허용 목록의 약점**: MDN은 허용 목록 CSP가 "의도치 않게 안전하지 않은 도메인을 허용하는 경우가 많고" 크고 유지가 어렵다고 쓴다(예: Google Analytics 연동에 **구글 도메인 187개**를 추가해 달라는 요청). OWASP도 지나치게 세분되거나 느슨한 비엄격 정책은 우회와 보호 상실로 이어진다고 경고한다.
- **엄격 CSP**: 호스트가 아니라 **nonce 또는 해시**로 스크립트를 허용한다(`script-src 'nonce-{RANDOM}'; object-src 'none'; base-uri 'none'`). nonce는 응답마다 예측 불가능하게 새로 만들어야 하고, 해시는 공백 하나만 바뀌어도 깨진다.
- **우회로 사례(일반 지식, 위 두 문서엔 없음)**: 허용된 호스트에 JSONP 엔드포인트나 오픈 리다이렉트가 있으면 공격자가 그 출처를 통해 자기 자원을 불러올 수 있다. 이미지 쪽에서는 [EchoLeak](#echoleak)이 허용 목록에 있던 Teams 미리보기 API가 대신 외부 URL을 가져와 줘서 우회로가 됐다(해당 논문 기준). 만료된 도메인을 다른 사람이 등록해 쓰는 문제도 같은 부류다.
- **운영 습관**: ① 와일드카드·CDN 호스트를 줄인다 ② 사용하지 않는 도메인을 주기적으로 제거 ③ 프록시/리다이렉트 성격 엔드포인트가 목록에 있는지 점검 ④ `Content-Security-Policy-Report-Only`로 새 정책을 먼저 시험(OWASP) ⑤ 서드파티 스크립트는 SRI(`integrity`) 병행.

## 그림으로 보기
```mermaid
flowchart TD
  A["허용 목록: 도메인 N개"] --> B{"각 도메인에<br/>프록시·리다이렉트·JSONP 있나?"}
  B -->|"예"| X["우회로가 됨"]
  B -->|"아니오"| O["안전"]
  A --> E{"만료·미사용 도메인?"}
  E -->|"예"| Y["탈취 위험 — 제거"]
```
```mermaid
flowchart LR
  R["Report-Only로 시험"] --> T["위반 로그 확인"]
  T --> S["허용 목록 최소화"]
  S --> N["강제 모드 적용"]
```

## 예시
```http
# 나쁜 예: 넓은 허용
Content-Security-Policy: img-src * data:
# 나은 예: 최소 허용, 기본 차단
Content-Security-Policy: default-src 'none'; img-src 'self' https://images.example.com; script-src 'nonce-R4nd0m'; object-src 'none'; base-uri 'none'
```
AI 앱에서는 모델이 출력한 마크다운 이미지가 `img-src` 허용 도메인으로만 나가게 하는 것이 유출 방어의 마지막 층이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 허용 목록 CSP | 호스트 기준, 관리 어렵고 우회 위험 |
| 엄격 CSP | nonce·해시 기준(스크립트 제어에 권장) |
| [CSP](#csp) | 정책 자체 |
| [마크다운 유출](#data-exfiltration-markdown) | CSP 허용 도메인이 뚫리면 성립 |
| Report-Only | 차단 없이 위반만 보고 |

## 더 읽을거리
- [MDN — Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — default-src·img-src, 허용 목록 vs 엄격 CSP(열어 확인).
- [OWASP — CSP Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) — nonce·해시·Report-Only(열어 확인).
