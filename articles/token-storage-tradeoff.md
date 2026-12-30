# 토큰 저장 위치 트레이드오프

> 로그인 토큰을 브라우저 어디에 둘지의 선택. `localStorage`는 **스크립트가 읽을 수 있어 XSS에 약하고**, 쿠키는 **요청에 자동으로 실려 CSRF에 노출**된다. 그래서 보통 `HttpOnly`·`Secure`·`SameSite` 쿠키와 CSRF 방어를 함께 쓴다.

## 쉽게 말하면
집 열쇠를 현관 앞 화분 밑(localStorage)에 두면 마당에 들어온 누구나 꺼낸다. 열쇠를 문에 달린 자동 인식 장치(쿠키)에 맡기면 바깥 사람이 열쇠를 볼 수는 없지만, 누가 내 손을 잡아 문을 밀게 하는 속임수(CSRF)에 당할 수 있다. 어느 위험을 어떻게 막을지가 선택이다.

## 자세히
(OWASP HTML5 Security Cheat Sheet와 MDN의 쿠키 가이드, 앞서 읽은 OWASP CSRF 치트시트를 근거로 했다. OWASP JWT 치트시트에서는 저장 위치 절을 찾지 못했다.)
- **Web Storage(OWASP HTML5)**: "세션 식별자를 localStorage에 저장하지 말라. 그 데이터는 항상 JavaScript로 접근 가능하다." XSS 취약점 하나가 이 객체 안의 모든 데이터를 훔치는 데 쓰일 수 있다. 대신 **`httpOnly` 쿠키**를 권한다. 지속성이 필요 없으면 `sessionStorage`(창·탭 단위)가 낫지만 세션 토큰에는 여전히 안전한 곳이 아니다.
- **쿠키 속성(MDN)**
  | 속성 | 효과 |
  |---|---|
  | `HttpOnly` | JavaScript가 읽지 못함. XSS로 인한 쿠키 탈취 완화(XSS 자체는 못 막음) |
  | `Secure` | HTTPS로만 전송. 중간자 도청 방지 |
  | `SameSite` | 교차 사이트 요청에 쿠키를 보낼지 결정. `Strict`/`Lax`/`None`(None은 Secure 필수). CSRF 일부 완화 |
  | `Max-Age`/`Expires` | 수명. 민감한 쿠키는 짧게. 로그인 시 세션 쿠키 재발급으로 세션 고정 방지 |
  쿠키 접두사 `__Host-`(Secure, Domain 없음, Path=/), `__Secure-`는 심층 방어다.
- **트레이드오프 정리(해석)**
  | 위치 | 강점 | 약점 |
  |---|---|---|
  | localStorage | 구현 단순, 자동 전송 없음(CSRF 걱정 적음) | XSS가 곧 토큰 탈취, 영구 보관 |
  | sessionStorage | 탭 종료 시 삭제 | 여전히 스크립트가 읽음 |
  | HttpOnly+Secure+SameSite 쿠키 | JS로 못 읽음, 수명·범위 제어 | 자동 전송 → CSRF 방어(토큰·Origin 검증) 필요 |
  | 메모리 변수 | 가장 짧게 존재 | 새로고침 시 사라져 재인증 필요 |
- **현실적 조합**: 세션 토큰은 `HttpOnly; Secure; SameSite=Lax` 이상 쿠키, 상태 변경 요청은 CSRF 방어([CORS와 CSRF](#cors-vs-csrf)), XSS 자체를 줄이는 콘텐츠 보안 정책·출력 이스케이프를 병행한다.
- **AI 앱 관점(해석)**: AI 챗봇 프런트엔드가 API 키를 브라우저에 넣으면 누구나 꺼낼 수 있다. 모델 API 키는 서버에서만 쓰고 브라우저에는 짧게 사는 사용자 토큰만 둔다.

## 그림으로 보기
```mermaid
flowchart TD
  T["로그인 토큰"] --> L["localStorage"]
  T --> C["HttpOnly 쿠키"]
  L --> X["XSS 한 방에 탈취"]
  C --> F["요청에 자동 첨부"]
  F --> R["CSRF 방어 필요<br/>SameSite·토큰·Origin"]
```
```mermaid
flowchart LR
  S["서버"] -- "Set-Cookie: HttpOnly; Secure; SameSite=Lax" --> B["브라우저"]
  B -- 자동 전송 --> S
  J["페이지의 JS"] -. 읽기 불가 .-> B
```

## 예시
```http
Set-Cookie: __Host-sid=abc123; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=3600
```
- 단일 페이지 앱이 JWT를 localStorage에 두었다가 XSS로 계정이 탈취된 사례를 가정하고, 쿠키 방식으로 옮기며 CSRF 토큰을 추가한다.
- 교육 활용: 화분(localStorage) 대 자동 인식 장치(쿠키) 비유로 두 위험을 나눠 설명하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| XSS | 내 페이지에 악성 스크립트가 실행 → 읽을 수 있는 저장소가 위험 |
| CSRF | 자동 전송되는 인증에 올라타는 요청 위조 |
| HttpOnly | XSS의 피해를 줄이는 쿠키 속성 |
| [CORS와 CSRF](#cors-vs-csrf) | 요청 위조 방어와의 관계 |

## 더 읽을거리
- [OWASP HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html) — Web Storage에 세션 ID를 두지 말라는 권고(직접 읽음).
- [MDN — HTTP cookies (Security)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) — Secure·HttpOnly·SameSite·접두사(직접 읽음).
