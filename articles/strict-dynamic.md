# strict-dynamic

> `'strict-dynamic'`은 **nonce·해시로 승인된 신뢰 스크립트가 불러오는 추가 스크립트를 따로 승인하지 않아도 허용**하는 CSP 키워드. 제3자 스크립트 관리에 편하지만 정책을 약화시킨다.

## 쉽게 말하면
신뢰하는 직원이 데려온 동료는 별도 출입증 없이 들어올 수 있게 하는 것이다. 편하지만 직원이 낯선 사람을 데려오면 막을 수 없다.

## 자세히
(MDN CSP 문서 직접 확인.)
```http
Content-Security-Policy:
  script-src 'nonce-{RANDOM}' 'strict-dynamic';
  object-src 'none';
  base-uri 'none';
```
- **엄격한 CSP**는 호스트 허용 목록(우회되기 쉽고 관리 어려움) 대신 nonce나 해시를 쓴다.
- `'strict-dynamic'`은 nonce·해시로 승인된 신뢰 스크립트가 로드하는 스크립트에 별도 nonce를 요구하지 않는다.
- **경고**: 신뢰 스크립트가 공격자가 통제하는 입력으로 `<script>` 요소를 만들면 CSP가 막지 못한다.
- `object-src 'none'`, `base-uri 'none'`을 함께 둔다.

## 그림으로 보기
```mermaid
flowchart TD
  A["nonce로 승인된 스크립트"] --> B["동적으로 추가 로드"]
  B --> C["strict-dynamic: 별도 승인 불필요"]
  C --> W["신뢰 스크립트가 오염되면 우회됨"]
```

## 예시
태그 매니저 스크립트만 nonce로 승인하고, 그것이 불러오는 광고·분석 스크립트는 strict-dynamic으로 허용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| strict-dynamic | 신뢰 전파, 편의 ↑ 안전 ↓ |
| 호스트 허용 목록 | 우회 쉬움 |

## 더 읽을거리
- [MDN: Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — 직접 읽음.
