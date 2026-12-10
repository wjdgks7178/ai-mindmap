# __Host- 쿠키 접두사

> `__Host-` 접두사가 붙은 쿠키는 **`Secure`, `Domain` 없음, `Path=/`** 를 만족해야 하며 브라우저가 어기면 거부한다. 다른 경로·하위 도메인에서 덮어쓰기 어렵다.

## 쉽게 말하면
금고에 "본점 전용" 도장이 찍혀 있어 지점이나 위조 사이트가 같은 이름 금고를 만들 수 없는 것과 같다.

## 자세히
(MDN 쿠키 문서 직접 확인.)
| 접두사 | 요구사항 |
|---|---|
| `__Secure-` | `Secure` + HTTPS로 설정 |
| `__Host-` | `Secure`, **`Domain` 금지**, `Path=/`. 호스트 전용, 어떤 경로에서도 덮어쓰기 불가 |
| `__Http-` | `Secure` + `HttpOnly`, JS로 설정·변경 불가 |
| `__Host-Http-` | `__Host-` + `HttpOnly` |
- 접두사는 브라우저가 **속성 규칙을 강제**하게 한다. 서버는 접두사를 포함한 전체 이름을 확인해야 한다(브라우저가 접두사를 떼지 않는다).
```http
Set-Cookie: __Host-session=a3fWa; Path=/; Secure; HttpOnly; SameSite=Lax
```

## 그림으로 보기
```mermaid
flowchart LR
  A["__Host-session"] --> B{"Secure, Domain 없음, Path=/ ?"}
  B -->|예| OK["저장됨"]
  B -->|아니오| X["브라우저가 거부"]
```

## 예시
세션 쿠키 이름을 `__Host-session`으로 해 하위 도메인에서 덮어쓰는 공격(쿠키 토싱)을 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| __Secure- | HTTPS 강제 |
| __Host- | HTTPS + 호스트 전용 + 루트 경로 |

## 더 읽을거리
- [MDN: Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) — 직접 읽음.
