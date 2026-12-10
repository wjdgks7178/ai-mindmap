# CSP nonce

> CSP에서 **서버가 승인한 `<script>`·`<style>`에만 일회용 값(nonce)을 붙여** 허용하는 방식. 응답마다 새로, 추측 불가능하게 만들어야 한다.

## 쉽게 말하면
행사장 출입 팔찌를 입장 때마다 새 색으로 발급해, 베낀 팔찌로는 못 들어오게 하는 것과 같다.

## 자세히
(MDN CSP 문서 직접 확인.)
```http
Content-Security-Policy: script-src 'nonce-416d1177-4d12-4e3b-b7c9-f6c409789fb8'
```
```js
const nonce = crypto.randomUUID(); // 응답마다 새 nonce
res.setHeader("Content-Security-Policy", `script-src 'nonce-${nonce}'`);
// <script nonce="${nonce}" src="/main.js"></script>
```
- 브라우저는 `nonce` 속성이 정책 값과 일치하는 스크립트만 실행한다. `<script>`와 `<style>` 요소에만 적용된다.
- **nonce는 HTTP 응답마다 고유하고 예측 불가능해야 한다.** 재사용·추측 가능한 nonce는 공격자가 주입한 스크립트도 통과시킨다.
- 매번 새 nonce가 필요하므로 완전 정적 HTML은 서빙할 수 없고 템플릿 엔진을 써야 하며, nonce는 자기 `<script>` 태그에만 넣는다.
- 정적 콘텐츠에는 해시 기반(`sha256-...`)을 대안으로 쓴다. 외부 스크립트는 `integrity` 속성도 필요하고 내용이 바뀌면 해시를 다시 계산해야 한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서버
  participant B as 브라우저
  S->>B: 응답 + CSP nonce-X + script nonce=X
  B->>B: nonce 일치하는 스크립트만 실행
```

## 예시
템플릿 엔진이 응답마다 nonce를 만들어 CSP 헤더와 모든 자체 스크립트 태그에 같이 넣는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| nonce | 응답마다 새 값 |
| 해시 | 스크립트 내용에 고정 |

## 더 읽을거리
- [MDN: Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — 직접 읽음.
