# 크롤러 신원 투명성

> 자사 크롤러가 **누구인지(이름·연락처·IP 대역)를 공개**하고, 사이트 주인의 요청(robots.txt, 차단)을 받으면 멈추는 약속. 신원을 밝혀야 사이트 쪽이 "허용할 봇"과 "막을 봇"을 구별할 수 있다.

## 쉽게 말하면
방문 판매원이 명찰과 회사 연락처를 달고 오면 집주인은 문을 열지 말지 판단할 수 있다. 명찰 없이 오면 일단 의심하고 막을 수밖에 없다. 크롤러의 명찰이 User-agent 이름과 공개 IP 목록이다.

## 자세히
(RFC 9309 본문, Google의 크롤러 검증 문서, 앞서 읽은 Cloudflare Verified bots 문서를 열어 확인했다.)
- **User-agent와 제품 토큰(RFC 9309)**: 크롤러는 robots.txt에서 자신에게 맞는 그룹을 **제품 토큰**으로 찾는다. 토큰은 문자·밑줄·하이픈만 쓸 수 있고, 대소문자를 구분하지 않고 맞춰야 한다. 여러 그룹이 맞으면 규칙을 합치고, 없으면 `*` 그룹을 쓴다. 따라서 토큰 이름을 정해 공개하고 바꾸지 않아야 사이트가 규칙을 쓸 수 있다.
- **robots.txt는 접근 통제가 아니다(RFC 9309)**: 규칙은 "접근 권한 부여가 아니다"라고 명시하며, 경로를 적으면 오히려 공개적으로 드러난다. 실제 제한은 HTTP 인증 같은 응용 계층 통제로 해야 한다. 그래서 신원 공개와 준수는 수집하는 쪽의 책임이다.
- **IP 검증(Google 문서)**: 사이트는 역방향 DNS(IP → `googlebot.com` 등) 조회 후 정방향 DNS로 같은 IP인지 확인하거나, 크롤러 유형별 공개 JSON IP 대역 목록(`common-crawlers.json`, `special-crawlers.json`, `user-triggered-fetchers*.json` 등)과 대조해 진짜 Googlebot인지 가려낸다. 이런 검증이 가능하도록 IP 대역과 역방향 DNS를 공개하는 것이 투명성의 실무다.
- **검증된 봇의 조건(Cloudflare)**: 암호 서명(Web Bot Auth), 공개 IP 목록과 안정적 UA, 역방향 DNS 중 하나로 신원을 밝히고, robots.txt와 크롤 지시를 지키며 합리적 요청률을 유지하고 사이트 주인의 선호를 회피하지 않아야 한다.
- **체크리스트(제안)**: ① 고유한 제품 토큰과 UA 문자열에 정보 페이지 URL 포함 ② 연락처(이메일) 공개 ③ IP 대역·역방향 DNS 공개와 갱신 ④ robots.txt 변경 후 24시간 이내 반영([RFC 9309의 캐시 규칙](#rfc9309-4xx-5xx-handling)) ⑤ 차단·삭제 요청을 받으면 수집 중단과 기록 ⑥ 요청률 제한, 야간·부하 시 감속 ⑦ 용도별(학습·검색·사용자 요청) 봇을 나눠 운영([AI 크롤러 목록](#ai-bot-user-agent-list)).

## 그림으로 보기
```mermaid
flowchart LR
  C["크롤러"] --> I["UA 이름, 연락처, 정보 페이지"]
  C --> N["공개 IP 대역, 역방향 DNS"]
  I --> S["사이트: 허용 또는 차단 판단"]
  N --> S
  S --> R["요청이 오면 크롤러는 중단"]
```
```mermaid
flowchart TD
  U["신원 숨김"] --> B["차단과 불신"]
  T["신원 공개와 준수"] --> A["허용 가능성, 분쟁 감소"]
```

## 예시
```
User-Agent: ExampleResearchBot/1.0 (+https://example.org/bot; bot@example.org)
```
- 대학 연구실이 크롤러에 위 UA를 쓰고, 정보 페이지에 목적·IP 대역·차단 방법을 적는다.
- 교육: 서로 다른 세 봇의 정보 페이지를 열어 위 체크리스트를 채우게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 신원 투명성 | 크롤러가 누구인지 밝히는 행위 |
| 신원 위장 | UA를 속여 차단을 피하려는 행위 |
| robots.txt | 사이트가 크롤러에 내는 요청. 접근 통제 아님 |
| [WAF 봇 점수 차단](#waf-bot-score-blocking) | 사이트 쪽의 집행 수단 |

## 더 읽을거리
- [RFC 9309: Robots Exclusion Protocol](https://datatracker.ietf.org/doc/html/rfc9309) — 제품 토큰, "접근 권한 부여 아님".
- [Google: Verifying Googlebot](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot) — 역방향·정방향 DNS, IP 대역 JSON.
- [Cloudflare: Verified bots](https://developers.cloudflare.com/bots/concepts/bot/verified-bots/) — 검증 조건.
