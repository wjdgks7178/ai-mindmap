# SameSite 쿠키

> 쿠키 속성 `SameSite`는 **교차 사이트 요청에 쿠키를 보낼지**를 정한다: `Strict`, `Lax`, `None`. CSRF 완화에 도움이 되지만 단독 방어는 아니다.

## 쉽게 말하면
회원 전용 쿠폰은 가게 안에서만 쓰게 할지(Strict), 가게로 가는 링크를 눌러 올 때도 쓰게 할지(Lax), 어디서든 쓰게 할지(None) 정하는 것이다.

## 자세히
(MDN 쿠키 문서 직접 확인.)
| 값 | 동작 | 용도 |
|---|---|---|
| `Strict` | 쿠키 사이트에서 시작된 요청에만 전송 | 인증, 장바구니 |
| `Lax` | 사이트로의 최상위 탐색(링크 클릭)에도 전송 | 일반 |
| `None` | 교차 사이트를 포함한 모든 요청, **`Secure` 필요** | 서드파티 임베드 |
- `SameSite`가 없으면 일부 브라우저는 `Lax`로 취급한다.
- CSRF 방어에 도움이 되지만 **완전한 방어는 아니다**(CSRF 토큰 병용).
- 세션 쿠키 권장: `Secure; HttpOnly; SameSite=Lax`(또는 Strict).
```http
Set-Cookie: id=a3fWa; Max-Age=2592000; Secure; HttpOnly; SameSite=Lax; Path=/
```

## 그림으로 보기
```mermaid
flowchart TD
  R["교차 사이트 요청"] --> S{"SameSite"}
  S -->|Strict| X["쿠키 미전송"]
  S -->|Lax| T["최상위 탐색만 전송"]
  S -->|None+Secure| A["항상 전송"]
```

## 예시
결제 확인 쿠키는 Strict, 일반 로그인 세션은 Lax.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Strict | 가장 엄격 |
| Lax | 링크 이동 허용 |
| None | 모두 허용(Secure 필요) |

## 더 읽을거리
- [MDN: Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) — 직접 읽음.
