# unsafe-inline·unsafe-eval

> `'unsafe-inline'`은 인라인 스크립트·이벤트 핸들러·`javascript:` URL을, `'unsafe-eval'`은 `eval()`을 허용한다. 둘 다 XSS 위험이 커서 피한다.

## 쉽게 말하면
문을 잠가 두고 "잠금 해제 키워드"를 붙이면 잠금이 무의미해지는 것과 같다.

## 자세히
(MDN CSP 문서 직접 확인.)
- **`'unsafe-inline'`**: 인라인 스크립트, 이벤트 핸들러, `javascript:` URL을 다시 허용(가장 흔한 XSS 경로). 지시어에 **nonce나 해시가 있으면 브라우저는 `'unsafe-inline'`을 무시**한다.
- **`'unsafe-eval'`**: `eval()`, `Function()`, `setTimeout`/`setInterval`의 문자열 인자를 허용. nonce·해시와 함께여도 여전히 동작한다. `eval()`을 없앨 수 없다면 Trusted Types를 지원하는 브라우저에서만 적용되는 `'trusted-types-eval'`이 더 안전한 대안.
- 위험 예: `Content-Security-Policy: default-src 'self' 'unsafe-inline'`.
- 도입 전 `Content-Security-Policy-Report-Only`로 영향을 확인한다(위반은 보고만, 차단 안 함. `<meta>`로는 불가).

## 그림으로 보기
```mermaid
flowchart TD
  A["unsafe-inline"] --> X["인라인 XSS 허용"]
  B["unsafe-eval"] --> Y["eval 기반 공격 허용"]
  C["nonce/해시"] --> OK["필요한 스크립트만 허용"]
```

## 예시
마이그레이션: report-only로 위반 수집 → 인라인 스크립트에 nonce 부여 → unsafe-inline 제거.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| unsafe-inline | 인라인 전면 허용 |
| nonce·해시 | 선별 허용 |

## 더 읽을거리
- [MDN: Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — 직접 읽음.
