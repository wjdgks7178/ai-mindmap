# 미디어 타입 버전

> API 버전을 URL이 아니라 **`Accept` 헤더의 미디어 타입**(예: `application/vnd.example.v2+json`)으로 표시하는 방식. 같은 주소(URI)가 클라이언트가 요청한 표현(버전)에 따라 다른 형식으로 응답한다. 콘텐츠 협상 기능을 버전에 쓰는 것이다.

## 쉽게 말하면
같은 식당 주소에서 손님이 "한국어 메뉴판으로 주세요" 하고 언어를 고르듯, 같은 URL에서 "2번 버전 형식으로 주세요"라고 요청 헤더로 고르는 것이다. 주소를 바꾸지 않아도 버전을 선택할 수 있다.

## 자세히
(RFC 9110 "HTTP Semantics"의 `Accept`와 RFC 6838 "Media Type Specifications and Registration Procedures"를 2026-12-14에 읽었다. 버전 표기 관행은 이 지도의 정리다.)
- **`Accept`(RFC 9110 12.5.1)**: 사용자 에이전트가 **선호하는 응답 미디어 타입**을 밝히는 요청 헤더다. 형식은 `Accept = #( media-range [ weight ] )`이며 `*/*`(모든 타입), `type/*`, `type/subtype`을 쓸 수 있고 `charset` 같은 매개변수와 품질 값 `q`를 붙일 수 있다.
- **vendor 트리(RFC 6838)**: 특정 제품이나 업체의 미디어 타입은 앞에 **`vnd.`**가 붙은 서브타입으로 등록한다. 예: `vnd.mudpie`, `vnd.bigcompany.funnypictures`. 업체명 뒤에 제품 이름이 오는 형태다.
- **버전 표기 관행(해석)**: `Accept: application/vnd.example.v2+json`처럼 vendor 타입에 버전을 넣거나, `application/vnd.example+json; version=2`처럼 매개변수로 넣는다. 서버는 요청된 타입을 보고 알맞은 표현을 반환한다. 이는 REST 순수주의에서 URI는 자원을 가리키고 표현은 협상한다는 입장과 맞는다.
- **장점(해석)**: URL이 안정적이다. 클라이언트가 점진적으로 이전할 수 있다. 자원별로 버전을 따로 올릴 수 있다.
- **단점(해석)**: 브라우저 주소창이나 단순 도구로 시험하기 불편하고 캐시·프록시에서 `Vary: Accept` 처리가 필요하다. 문서화와 디버깅이 URL 버전(`/v2/…`)보다 어렵다. 헤더를 안 보내는 클라이언트의 기본 버전을 정해야 한다.
- **선택 기준(제안)**: 공개 API의 단순함이 우선이면 URL 버전, 자원별 정교한 진화와 URI 안정성이 우선이면 미디어 타입 버전. 어느 쪽이든 [호환 변경 규칙](#breaking-vs-compatible-change)이 먼저다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant S as 서버
  C->>S: GET /orders/1 · Accept: application/vnd.example.v2+json
  S-->>C: 200 · Content-Type: application/vnd.example.v2+json
```
```mermaid
flowchart LR
  U["URL 버전<br/>/v2/orders"] --- M["미디어 타입 버전<br/>Accept 헤더"]
```

## 예시
```bash
curl -H "Accept: application/vnd.example.v2+json" https://api.example.com/orders/1
```
- 교육 소재: 같은 URL에서 요청 헤더에 따라 JSON/XML이나 다른 버전이 오는 콘텐츠 협상을 `curl`로 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| URL 버전 | `/v2/…`로 표시. 단순·눈에 보임 |
| 미디어 타입 버전 | `Accept` 헤더로 표시. URI 안정 |
| 쿼리 파라미터 버전 | `?version=2`. 간단하지만 캐시 키 주의 |
| `Content-Type` | 보내는 본문의 타입. `Accept`는 받고 싶은 타입 |

## 더 읽을거리
- [RFC 9110 HTTP Semantics — 12.5.1 Accept](https://www.rfc-editor.org/rfc/rfc9110) — Accept 헤더 정의(직접 읽음).
- [RFC 6838 Media Type Specifications](https://www.rfc-editor.org/rfc/rfc6838) — vnd. 벤더 트리(직접 읽음).
