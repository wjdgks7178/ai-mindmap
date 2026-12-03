# HTTP 402 Payment Required

> 402는 "결제가 있어야 이 자원을 줄 수 있다"는 뜻으로 HTTP가 오래전에 예약만 해 둔 상태 코드다. 표준 사용법이 없어 방치돼 왔는데, **AI 크롤러에게 크롤링 요금을 알리는 신호**로 다시 쓰이기 시작했다.

## 쉽게 말하면
편의점 문 앞에서 "계산하셔야 들어갈 수 있어요"라고 막는 점원 같다. 404는 "없어요", 403은 "들어올 수 없어요"인데 402는 "돈을 내면 들어올 수 있어요"다. 문제는 점원마다 계산 방법을 다르게 말한다는 것이다.

## 자세히
- **표준 지위(MDN 직접 읽음)**: 디지털 현금·소액결제를 염두에 두고 만든 4xx 코드이며, MDN은 **"예약됐지만 정의되지 않음(reserved)"**이라고 한다. HTTP 의미론 사양(RFC 9110)에 올라 있으나 표준 사용 관습이 없고, 응답 형식은 구현마다 다르며, 브라우저는 특별히 처리하지 않고 일반 4xx 오류로 보여 준다. 실제로는 일부 결제 API가 결제 실패(카드 만료 등) 때 쓰기도 한다.
- **Cloudflare pay per crawl(2025-07-01 공식 블로그 직접 읽음, 비공개 베타)**: 402로 "이 자원은 결제가 필요하다"를 알리고, 가격 협의에 헤더를 쓴다. `crawler-price`(402 응답에 설정 가격, 예: USD), `crawler-exact-price`(크롤러가 그 가격에 동의하며 재시도), `crawler-max-price`(첫 요청에서 최대 지불 의사), `crawler-charged`(200 응답에서 과금 확인). 흐름은 두 가지: **발견 우선**(먼저 요청 → 402와 가격 → 동의해 재요청)과 **의도 우선**(처음부터 최대 가격 제시, 설정 가격이 그 이하면 200과 `crawler-charged`, 높으면 402). 가격 선언 헤더는 요청당 하나만 쓴다. 잘못된 요청도 402를 받는다. 신원은 **Web Bot Auth·HTTP 메시지 서명**(`Signature-Agent`, `Signature-Input`, `Signature`, Ed25519 키쌍)으로 증명하고 크롤러는 사전 등록해야 한다.
- **RSL과의 연결(RSL 사양 직접 읽음)**: RSL의 CAP는 라이선스가 필요하면 `402`, 금지된 용도면 `403`, 인증 실패면 `401`을 쓴다. `401`/`402` 응답에 `Link` 헤더나 인라인 RSL 본문을 실어 조건을 알려 줄 수 있다. 즉 402는 "돈 내고 라이선스를 얻으라"는 **신호**이고, 가격·조건 자체는 RSL이나 헤더가 담는다.
- **한계**: 402의 형식이 표준화되지 않아 사업자(Cloudflare, RSL, 결제 API)마다 의미와 헤더가 다르다. 특정 사업자의 방식은 그 사업자의 서비스 안에서만 통한다. 또 크롤러 신원이 확인되지 않으면 요금 청구 자체가 어렵다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 크롤러
  participant S as 서버
  C->>S: GET /article
  S-->>C: 402 + crawler-price: USD 0.01
  C->>S: GET /article + crawler-exact-price: USD 0.01
  S-->>C: 200 + crawler-charged
```
```mermaid
flowchart LR
  A["401: 인증 필요"] --> B["402: 결제·라이선스 필요"]
  B --> C["403: 금지된 용도"]
  C --> D["404: 자원 없음"]
```

## 예시
```http
GET /article/123
crawler-max-price: USD 0.02
Signature-Agent: "https://bot.example"
```
→ 설정 가격이 0.01이면 `200` + `crawler-charged`, 0.05면 `402` + `crawler-price`.
- 업무 장면: 출판사가 AI 크롤러에는 402로 가격을 알리고 사람 독자에게는 그대로 열어 둔다.

## 헷갈리는 것과 비교
| 코드 | 의미 |
|---|---|
| 401 | 인증이 필요하거나 실패 |
| 402 | 결제(또는 라이선스)가 필요 |
| 403 | 용도·사용자 자체가 금지 |
| [OLP](#rsl-license-server-olp) | 402 뒤에 토큰을 발급하는 절차 |

## 더 읽을거리
- [402 Payment Required (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/402) — 예약된 코드·구현 편차(직접 읽음).
- [Introducing pay per crawl (Cloudflare, 2025-07-01)](https://blog.cloudflare.com/introducing-pay-per-crawl/) — 402 기반 가격 협의 헤더(직접 읽음).
- [RSL 1.0 Specification](https://rslstandard.org/rsl) — CAP의 401·402·403 응답(직접 읽음).
