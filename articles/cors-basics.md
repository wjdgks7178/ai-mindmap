# CORS 오류 이해

> CORS는 브라우저의 **동일 출처 정책**을 서버가 **허락**으로 풀어 주는 규칙이다. 웹앱에서 "CORS 오류"가 났다면 대부분 서버 응답에 허용 헤더가 없거나 맞지 않는 것이다.

## 쉽게 말하면
회사 건물 보안 규칙과 같다. 다른 회사 직원(다른 출처의 스크립트)이 우리 서류(응답)를 읽으려면 우리 쪽에서 "이 회사 직원은 열람 허용" 하고 명단에 올려 줘야 한다.

## 자세히
MDN CORS 가이드를 확인했다.
- **출처(origin)** = 스킴+호스트+포트. `https://a.com`과 `http://a.com`, `https://a.com:8443`은 모두 다른 출처.
- **동일 출처 정책**: 스크립트는 자기 출처의 응답만 읽을 수 있다. CORS는 서버가 `Access-Control-Allow-Origin`으로 읽기를 허용하는 방식. 요청은 **이미 서버로 가서 처리될 수 있고**, 막는 것은 스크립트가 **응답을 읽는 것**이다.
- **단순 요청**(GET·HEAD·POST, 안전 목록 헤더, Content-Type이 form/text 계열)은 바로 전송. **그 밖**(예: `Content-Type: application/json`, 커스텀 헤더)은 먼저 `OPTIONS` **사전 요청(preflight)**을 보내고 서버가 `Access-Control-Allow-Methods/Headers`로 승인해야 실제 요청이 간다.
- **자격 증명(쿠키)**: 기본은 보내지 않음. `credentials: "include"`를 쓰면 서버가 특정 출처(와일드카드 `*` 불가)와 `Access-Control-Allow-Credentials: true`를 줘야 한다.
- **자주 보는 오류와 해결**: "No 'Access-Control-Allow-Origin' header" → 서버에 헤더 추가 또는 **자기 백엔드로 프록시**. 출처 불일치(http/https, www) → 정확한 출처 허용. "preflight did not succeed" → `OPTIONS`에 2xx(204)+CORS 헤더를 응답, **인증 미들웨어보다 먼저** 처리.
- 오해: 브라우저 보안 끄기는 해결책이 아니다. CORS는 `curl`·서버 호출을 막지 않으므로 **서버 측 인증·권한**은 별도로 필요하다.
- AI 앱 주의: 브라우저에서 LLM API를 직접 호출하면 API 키가 노출된다. 보통 자기 서버(백엔드)를 거친다(일반 권고).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant B as 브라우저(foo.example)
  participant S as 서버(bar.other)
  B->>S: OPTIONS (preflight, Origin 포함)
  S-->>B: 204 + Allow-Origin·Methods·Headers
  B->>S: 실제 POST (JSON)
  S-->>B: 응답 + Allow-Origin
```
```mermaid
flowchart TD
  E["CORS 오류"] --> Q{"서버에 허용 헤더가 있나"}
  Q -->|"없음"| A["서버에 헤더 추가 또는 백엔드 프록시"]
  Q -->|"있으나 불일치"| B["정확한 출처·메서드·헤더 허용"]
  Q -->|"OPTIONS 실패"| C["OPTIONS를 인증 전에 처리"]
```

## 예시
- 프론트(`localhost:3000`)에서 백엔드(`localhost:8000`)를 호출하면 포트가 달라 다른 출처 → 백엔드에 `localhost:3000` 허용.
- 바이브코딩 중 AI가 "CORS 때문에 안 된다"고 하면 `Access-Control-Allow-Origin`과 OPTIONS 처리를 점검하라고 지시한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CORS | 브라우저가 스크립트의 응답 읽기를 통제 |
| 인증/인가 | 누가 접근할 수 있는지(서버 측) |
| 방화벽 | 네트워크 단 접근 통제 |
| [HTTP 기초](#http-basics) | 헤더·메서드의 기본 |

## 더 읽을거리
- [CORS (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) — 전체 가이드.
