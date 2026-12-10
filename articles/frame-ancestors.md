# frame-ancestors

> CSP의 **`frame-ancestors` 지시어는 어떤 사이트가 내 페이지를 프레임으로 삽입할 수 있는지** 정한다. 클릭재킹 방어에 쓰며 `X-Frame-Options`를 대체한다.

## 쉽게 말하면
내 가게 사진을 다른 가게 쇼윈도에 허락 없이 붙이지 못하게 하는 규칙이다.

## 자세히
(MDN CSP 문서 직접 확인.)
```http
Content-Security-Policy: frame-ancestors 'none'
```
- 사이트가 반드시 삽입돼야 하는 경우가 아니면 `'none'`을 쓴다.
- 특정 출처만 허용하려면 해당 출처를 나열한다(예: `frame-ancestors 'self' https://partner.example`).
- `X-Frame-Options`보다 **유연한** 지시어이며 이를 대체한다.
- 클릭재킹: 투명한 프레임으로 사용자가 모르게 버튼을 누르게 속이는 공격.

## 그림으로 보기
```mermaid
flowchart LR
  E["다른 사이트가 내 페이지를 iframe에 삽입"] --> F{"frame-ancestors 허용?"}
  F -->|none| X["차단"]
  F -->|허용 출처| OK["표시"]
```

## 예시
결제·로그인 페이지에는 `frame-ancestors 'none'`을 적용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| frame-ancestors | 내 페이지를 삽입하는 쪽 제한 |
| frame-src | 내가 삽입하는 대상 제한 |

## 더 읽을거리
- [MDN: Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — 직접 읽음.
