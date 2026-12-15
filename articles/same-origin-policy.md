# 동일 출처 정책

> 동일 출처 정책(same-origin policy)은 브라우저가 **한 출처의 문서·스크립트가 다른 출처의 자원을 읽거나 조작하는 것을 제한**하는 기본 보안 규칙이다. 출처는 **스킴(프로토콜)·호스트·포트**의 조합이다.

## 쉽게 말하면
아파트 각 호수의 문은 잠겨 있어서 옆집 사람이 마음대로 들어와 물건을 볼 수 없다. 브라우저도 다른 사이트(다른 호수)가 내 로그인 상태를 이용해 내 메일 내용을 읽지 못하게 막는다. 허락(CORS)이 있어야 옆집이 문을 열어 준다.

## 자세히
MDN의 「Same-origin policy」를 직접 열어 확인했다.
- **목적**: 악의적인 사이트가 로그인한 사용자의 브라우저를 이용해 웹메일이나 사내망 같은 데이터를 읽는 것을 막는다.
- **출처의 정의**: 스킴, 호스트, 포트가 모두 같아야 같은 출처다(`http://`의 기본 포트는 80). MDN 표 — `http://store.company.com/dir/page.html` 기준으로 경로만 다른 URL은 같은 출처, **다른 프로토콜(`https`), 다른 포트(`:81`), 다른 호스트(`news.company.com`)**는 다른 출처다.
- **허용·차단**:
  - **교차 출처 쓰기**: 대체로 허용(링크, 리디렉션, 폼 제출). 일부 HTTP 요청은 CORS 사전 요청이 필요. 위조 쓰기는 CSRF 토큰으로 막는다.
  - **교차 출처 임베딩**: 대체로 허용(`<script src>`, `<img>`, `<iframe>` 등). `X-Frame-Options`로 프레임 삽입을 막을 수 있다.
  - **교차 출처 읽기**: 대체로 **차단**. 임베딩으로 이미지 크기 같은 정보가 새는 경우는 있다.
  - **스크립트 API 접근**: `window.parent`, `iframe.contentWindow` 등은 제한된 멤버만 노출. 출처 간 통신은 `window.postMessage`.
  - **저장소**: `localStorage`, IndexedDB는 출처별로 분리. 쿠키는 별도 규칙(도메인·상위 도메인).
- **완화**: 권장은 **CORS**(서버가 어떤 출처의 접근을 허용할지 HTTP 헤더로 지정). `document.domain` 설정은 **폐기 예정**으로 출처 보호를 약화하고 보안 버그를 낳는다.
- **AI·웹앱 개발과의 관계**: 브라우저에서 직접 외부 API(예: LLM API)를 호출하면 CORS에 막히거나 **API 키가 노출**된다. 그래서 서버가 중간에서 호출하는 구조가 흔하다(일반 설계 원칙).
- 한계: 이 정책은 브라우저의 규칙이며 서버 간 호출(curl, 백엔드)에는 적용되지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  A["https://app.example.com:443"] -->|"같은 출처"| B["https://app.example.com/api"]
  A -->|"다른 출처: 호스트"| C["https://api.example.com"]
  A -->|"다른 출처: 프로토콜"| D["http://app.example.com"]
  A -->|"다른 출처: 포트"| E["https://app.example.com:8443"]
```
```mermaid
flowchart TD
  S["동일 출처 정책"] --> W["쓰기: 대체로 허용"]
  S --> EM["임베딩: 대체로 허용"]
  S --> RD["읽기: 대체로 차단"]
  RD --> CORS["CORS로 서버가 허용"]
```

## 예시
- 내 웹앱(`https://app.example.com`)의 자바스크립트가 `https://api.other.com`에 `fetch`하면 다른 출처라 서버가 CORS를 허용해야 응답을 읽을 수 있다.
- 프런트엔드가 LLM API 키를 코드에 넣고 직접 호출하면 키가 노출되므로, 백엔드(같은 출처 `/api/chat`)가 대신 호출한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 같은 출처 | 스킴·호스트·포트 모두 동일 |
| 같은 사이트(site) | 등록 가능 도메인 기준, 출처보다 느슨 |
| [CORS](#cors-basics) | 서버가 교차 출처 접근을 허용하는 방법 |
| CSRF | 다른 사이트가 쓰기 요청을 위조하는 공격(읽기 차단과 별개) |

## 더 읽을거리
- [Same-origin policy (MDN)](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy) — 정의와 예시 표.
- [CORS (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) — 허용 방법.
