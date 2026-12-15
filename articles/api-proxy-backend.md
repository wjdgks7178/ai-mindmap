# API 프록시 백엔드

> API 프록시 백엔드는 브라우저(프런트엔드)가 외부 API를 직접 부르지 않고, **내 서버가 대신 외부 API를 호출**하도록 중간에 두는 구조다. API 키를 브라우저에 노출하지 않고 CORS 제약도 피하며, 사용량·입력 검증도 서버에서 통제한다.

## 쉽게 말하면
식당 홀 직원(브라우저)에게 주방 금고 열쇠(API 키)를 맡기지 않고, 홀 직원은 주문서만 주방 매니저(내 서버)에게 전달한다. 매니저가 열쇠로 재료를 꺼내 요리한다. 손님이 열쇠를 볼 일이 없다.

## 자세히
MDN의 동일 출처 정책·CORS 문서와 GitHub의 시크릿 스캐닝 문서를 근거로 정리했다. 구체적 구성은 이 지도의 설계 제안이다.
- **문제 1 — 키 노출**: 브라우저에서 실행되는 자바스크립트는 사용자가 볼 수 있다. 코드나 네트워크 탭에 API 키가 드러난다. GitHub 문서는 노출된 비밀은 **즉시 폐기·재발급**하라고 한다([gitignore로 비밀 제외](#gitignore-secrets)).
- **문제 2 — 교차 출처 제약**: 내 웹앱 출처와 외부 API 출처가 다르면 [동일 출처 정책](#same-origin-policy)이 교차 출처 **읽기를 대체로 차단**한다. 서버가 CORS 헤더로 허용해야 한다. JSON 본문이나 `Authorization` 헤더를 쓰면 [사전 요청](#preflight-options)도 발생한다.
- **프록시 구조**: `브라우저 → 내 서버(같은 출처 /api/chat) → 외부 API`. 브라우저는 같은 출처만 부르므로 CORS 문제가 사라지고, 키는 서버 환경변수에만 있다. 서버 간 호출에는 브라우저의 동일 출처 정책이 적용되지 않는다.
- **프록시에서 해야 할 일**(제안):
  1. **키 보관**: 환경변수·비밀 관리 도구. 저장소·프런트엔드 번들에 넣지 않는다.
  2. **인증·권한**: 로그인한 사용자만 호출하게 하고 사용자별 한도를 둔다. 프록시를 공개 엔드포인트로 두면 누구나 내 키로 호출해 비용이 샌다.
  3. **입력 검증·허용 목록**: 허용된 모델·매개변수·최대 길이만 통과시킨다(`max_tokens` 상한 등).
  4. **속도·지출 제한**: 사용자별 요청 수, 서버 측 [동시 실행 제한](#concurrency-limit).
  5. **로그와 오류 처리**: 외부 API의 오류·429를 사용자에게 알맞게 변환.
  6. **스트리밍**: 긴 응답은 서버가 스트림으로 전달.
- **자주 하는 실수**: 프록시를 만들었지만 인증 없이 열어 두기, CORS를 `*`로 허용해 아무 사이트에서나 호출, 키를 응답에 되돌려 보내기.
- 한계: 프록시는 키 노출을 막을 뿐 사용자 남용과 비용 통제는 별도 설계가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  B["브라우저 앱"] -->|"같은 출처 /api/chat"| P["내 서버(프록시)"]
  P -->|"서버 환경변수의 API 키"| X["외부 AI API"]
  X --> P
  P --> B
```
```mermaid
flowchart TD
  D["프런트엔드에서 직접 호출"] --> D1["키 노출"]
  D --> D2["CORS·사전 요청 문제"]
  Y["프록시 백엔드"] --> Y1["키 비공개"]
  Y --> Y2["인증·한도·검증 가능"]
```

## 예시
```js
// 서버(예: Node) — 키는 process.env에서
app.post("/api/chat", requireLogin, async (req, res) => {
  const body = { model: "허용된 모델", max_tokens: Math.min(req.body.max_tokens ?? 512, 1024),
                 messages: sanitize(req.body.messages) };
  const r = await fetch(EXTERNAL_API_URL, { method: "POST",
    headers: { "x-api-key": process.env.API_KEY, "content-type": "application/json" },
    body: JSON.stringify(body) });
  res.status(r.status).send(await r.text());
});
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| API 프록시 백엔드 | 서버가 대신 외부 API 호출, 키 비공개 |
| CORS 허용 | 브라우저가 외부 API를 직접 읽도록 서버가 허락 |
| 리버스 프록시 | 서버 앞단에서 요청을 전달하는 일반 구조 |
| [동일 출처 정책](#same-origin-policy) | 프록시를 쓰게 되는 이유 중 하나 |

## 더 읽을거리
- [Same-origin policy (MDN)](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy) — 교차 출처 읽기 차단.
- [Cross-Origin Resource Sharing (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) — 사전 요청·자격 증명.
- [About secret scanning (GitHub Docs)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) — 노출된 비밀 대응.
