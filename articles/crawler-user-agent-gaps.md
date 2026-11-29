# 크롤러 User-Agent 허점

> robots.txt는 크롤러의 이름(User-Agent)별로 규칙을 적기 때문에, 존재하지 않거나 회사가 인식하지 않는 이름을 막아 두면 정작 실제 크롤러는 막히지 않는다. 또 AI 회사가 늘수록 모든 이름을 빠짐없이 적기도 어렵다.

## 쉽게 말하면
건물 경비실에 "홍길동 출입 금지"라고 적어 두었는데 방문자가 실제로는 "홍길상"이라는 이름으로 오면 그냥 들어온다. 막고 싶은 사람의 정확한 이름을 알아야 하고, 이름이 바뀌거나 새 방문자가 생기면 명단을 계속 고쳐야 한다.

## 자세히
(Longpre 외, "Consent in Crisis", arXiv 2407.14933 v2 3절과 부록 B.2를 PDF에서 직접 확인. Anthropic 현재 안내는 support.claude.com 문서를 2026-11-29에 확인.)
- **구조**: robots.txt(Robots Exclusion Protocol)는 법적 강제력은 없지만 주요 검색엔진이 존중한다. 크롤러 이름별로 다른 지시를 줄 수 있어 Googlebot·CCBot(Common Crawl) 등으로 따로 쓴다.
- **인식되지 않는 이름**: 논문이 14,000개 도메인을 감사해 보니 웹사이트의 4.5%가 `anthropic-ai` 또는 `Claude-Web`을 막았지만 공식 크롤러 `ClaudeBot`은 막지 않았다. 논문은 이 둘을 "False Anthropic"으로 분류하고 Anthropic이 이 이름의 소유를 보고하지 않는다고 적는다. 기원과 이유는 불분명하다고 한다. 논문 부록은 이 둘을 "비공식이지만 널리 채택된" 이름으로 설명한다(anthropic-ai는 학습 크롤링 차단용, Claude-Web은 브라우징 질의용으로 추정).
- **빠진 회사**: AI 회사가 막힌 사이트에서 크롤러별 제한 확률(다른 AI 조직이 하나라도 제한될 때): OpenAI 91.5%, Common Crawl 83.4%, Anthropic 83.4%, Google-Extended 72.0%, False Anthropic 61.6%, Cohere 52.3%, Meta 52.2%, Internet Archive 32.3%, Google Search 17.1%. 작은 회사는 관리자가 모르거나 갱신하지 못해 누락되는 것으로 추정하며, 검색·아카이브는 일부러 열어 둔 것일 수 있다고 논문은 해석한다.
- **ToS와의 모순**: robots.txt와 이용 약관이 서로 다른 의도를 말하는 경우도 있다.
- **현재 Anthropic 안내(2026-11-29)**: 공식 크롤러는 `ClaudeBot`(학습용 수집), `Claude-User`(사용자 질문 때 페이지 가져옴), `Claude-SearchBot`(검색 품질용)이다. 차단은 해당 이름의 `User-agent` 아래 `Disallow: /`로 하고, 서브도메인마다 따로 적는다. 이 도움말에는 `anthropic-ai`·`Claude-Web`이 언급되지 않는다. IP 차단은 robots.txt 읽기를 막을 수 있어 비권장이라고 안내한다.
- **대응(제안)**: ① 각 회사의 공식 문서에서 현재 크롤러 이름 확인 ② 정기 점검 ③ 중요한 콘텐츠는 robots.txt에만 의존하지 않고 접근 제어(로그인·WAF)도 병행 ④ AI 크롤러 표준화가 필요하다는 논문의 제안.

## 그림으로 보기
```mermaid
flowchart LR
  R["robots.txt"] --> A["User-agent: anthropic-ai Disallow"]
  C["실제 크롤러 ClaudeBot"] --> X["규칙 없음 → 허용"]
  A -.->|"이름 불일치"| X
```
```mermaid
flowchart TD
  O["AI 회사 증가"] --> L["명단 누락"]
  N["이름 변경·신규"] --> L
  L --> G["의도와 다른 접근 허용"]
```

## 예시
- 사내 문서 사이트의 robots.txt에서 `ClaudeBot`, `GPTBot`, `Google-Extended`, `CCBot` 등을 최신 문서와 대조해 갱신.
- 교육 활용: "이름 기반 규칙"의 한계를 경비실 비유로 설명하고 로그 기반 점검을 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| User-Agent 허점 | 이름이 안 맞아 규칙이 무효 |
| [ToS vs robots.txt](#tos-vs-robots-txt) | 두 신호가 서로 모순 |
| IP 차단 | 이름이 아닌 주소 기반이나 robots.txt 접근까지 막을 수 있음 |

## 더 읽을거리
- [Consent in Crisis (arXiv 2407.14933)](https://arxiv.org/abs/2407.14933) — 14,000개 도메인 감사.
- [Anthropic 도움말: 웹 크롤링과 차단 방법](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — 현재 공식 크롤러.
