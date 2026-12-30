# CORS와 CSRF

> **CORS**는 다른 출처의 응답을 **내 페이지의 스크립트가 읽어도 되는지** 서버가 허락하는 브라우저 규칙이고, **CSRF**는 로그인된 사용자의 브라우저를 이용해 **원치 않는 요청을 보내게 만드는** 공격이다. CORS를 설정했다고 CSRF가 막히지는 않는다.

## 쉽게 말하면
CORS는 은행 창구가 "이 사람이 가져온 내 서류를 읽어도 된다"고 승인하는 절차다. CSRF는 누가 내 이름으로 몰래 송금 용지를 창구에 내미는 사건이다. 서류를 못 읽게 하는 승인 절차가 송금 용지가 접수되는 것까지 막아 주지는 않는다.

## 자세히
(MDN의 CORS 문서와 OWASP CSRF 방지 치트시트를 직접 읽었다. "CORS가 CSRF를 막지 못한다"는 MDN 설명의 함의이고, OWASP 페이지는 그 말을 직접 쓰지 않으며 관련 주의만 적는다.)
- **CORS(MDN)**: 동일 출처 정책에 따라 `fetch`·`XMLHttpRequest`는 같은 출처의 응답만 읽을 수 있고, 서버가 `Access-Control-Allow-Origin` 등 헤더로 허용하면 다른 출처도 읽을 수 있다. **단순 요청**(GET·HEAD·POST, 제한된 헤더·콘텐츠 유형)은 사전 확인 없이 서버에 도달하고, 그 밖의 요청은 브라우저가 먼저 `OPTIONS` **사전 요청(preflight)** 을 보낸다. 쿠키는 기본으로 교차 출처 요청에 안 실리며, 자격 증명을 쓰려면 `Access-Control-Allow-Credentials: true`와 `*`가 아닌 명시적 출처가 필요하다.
- **한계(MDN의 함의)**: CORS는 **응답을 읽는 것**을 제어할 뿐 요청이 **서버에 도착하는 것**은 막지 않는다. HTML `<form>` 제출은 이미 어느 출처로든 단순 요청을 보낼 수 있다. 서버가 요청을 처리하는지 여부는 서버가 따로 방어해야 한다.
- **CSRF 방어(OWASP)**: ① **동기화 토큰** — 세션별·요청별 비밀 토큰을 페이지에 넣고 상태 변경 요청마다 확인 ② **서명된 이중 제출 쿠키**(단순 쿠키 비교는 비권장) ③ **SameSite 쿠키**(Strict·Lax·None, 심층 방어이며 단독으로 충분하지 않음, Lax는 안전하지 않은 메서드만 막음) ④ **사용자 정의 헤더**(브라우저가 사전 요청을 요구하므로 교차 출처 위조를 막지만 CORS를 넓게 열면 우회 가능) ⑤ **Origin/Referer 검증**(전체 출처 비교, `Origin: null` 거부).
- **함께 보면**: 사용자 정의 헤더 방어는 CORS 설정에 의존하므로 CORS를 정규식으로 하위 도메인 전체에 열면 하위 도메인 탈취가 우회로가 된다.
- **한 줄 정리(해석)**: CORS = "누가 응답을 읽나", CSRF 방어 = "누가 요청을 보낼 수 있나(그리고 서버가 믿나)".

## 그림으로 보기
```mermaid
flowchart LR
  P["다른 출처 페이지의 스크립트"] -- 요청 --> S["내 서버"]
  S -- 응답 --> B["브라우저"]
  B -- "CORS 허락 있을 때만" --> P
```
```mermaid
flowchart TD
  A["공격자 페이지의 폼 제출"] --> S["은행 서버가 쿠키와 함께 요청 수신"]
  S --> Q{"CSRF 토큰·SameSite·Origin 검증?"}
  Q -- 없음 --> X["송금 실행"]
  Q -- 있음 --> O["거부"]
```

## 예시
- 내 API에 `Access-Control-Allow-Origin: *`를 두었다고 쿠키 기반 로그인 API가 CSRF에서 안전해지는 것이 아니다. 상태를 바꾸는 요청에는 토큰이나 `SameSite=Lax` 이상을 둔다.
- 교육 활용: 두 문장("누가 읽나"/"누가 보내나")을 빈칸에 채우고 사례 5개를 분류하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CORS | 교차 출처 응답 읽기 허락 규칙 |
| CSRF | 사용자 브라우저를 이용한 요청 위조 |
| XSS | 내 페이지에 악성 스크립트 삽입 |
| [토큰 저장 위치 트레이드오프](#token-storage-tradeoff) | 쿠키·localStorage의 CSRF·XSS 노출 차이 |

## 더 읽을거리
- [MDN — CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) — 단순·사전 요청, 헤더, 자격 증명(직접 읽음).
- [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — 토큰, SameSite, 헤더, Origin 검증(직접 읽음).
