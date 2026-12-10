# Fetch Metadata 헤더

> 브라우저가 요청에 붙이는 **`Sec-Fetch-Site` 같은 헤더로 요청이 같은 사이트에서 온 것인지 서버가 판단**하는 CSRF 방어. 교차 사이트의 안전하지 않은 메서드 요청을 거부한다.

## 쉽게 말하면
우편물에 "발송지: 같은 동네/다른 동네" 도장이 브라우저에 의해 찍혀 있어, 다른 동네 발송 우편은 걸러 내는 것이다.

## 자세히
(OWASP CSRF 방지 치트시트 직접 확인.)
- 문서: **`Sec-Fetch-Site`** 가 주된 신호이며 **교차 사이트 요청 중 안전하지 않은 메서드(POST 등)는 거부**한다.
- 이 헤더를 보내지 않는 브라우저를 위해 **대체(fallback)** 방어(토큰 등)를 둔다.
- 이 헤더는 사용자 스크립트가 위조할 수 없는 브라우저 부여 헤더라는 점이 장점(일반 설명).

## 그림으로 보기
```mermaid
flowchart TD
  R["요청 + Sec-Fetch-Site"] --> S{"cross-site + 안전하지 않은 메서드?"}
  S -->|예| X["거부"]
  S -->|아니오| OK["처리"]
```

## 예시
서버 미들웨어에서 `Sec-Fetch-Site: cross-site`인 POST를 거부.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Fetch Metadata | 브라우저가 알려 주는 출처 정보 |
| 토큰 | 서버가 발급한 증표 |

## 더 읽을거리
- [OWASP Cheat Sheet: CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — 직접 읽음.
