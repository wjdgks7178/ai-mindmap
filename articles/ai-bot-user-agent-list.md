# AI 크롤러 사용자 에이전트 목록

> robots.txt에서 AI 관련 수집을 허용·차단할 때 쓰는 봇 이름(토큰) 목록과 그 용도를 정리해 두고 정기적으로 갱신하는 관리 방식. 같은 회사도 **학습용·검색용·사용자 요청용**을 별도 이름으로 나누므로 하나만 막으면 나머지는 그대로다.

## 쉽게 말하면
건물 경비에게 "택배 기사는 들여보내되 홍보 영업은 막아 주세요"처럼 방문 목적별로 규칙을 정하는 것과 같다. 봇 이름이 목적을 나타내므로 이름 목록을 알아야 목적별로 정할 수 있다.

## 자세히
(OpenAI·Anthropic·Google·Common Crawl 공식 문서 페이지를 직접 열어 확인했다. 목록은 낡기 쉬우니 정기 점검이 필요하다.)
| 운영자 | 토큰 | 용도(문서 기준) | robots.txt 효과 |
|---|---|---|---|
| OpenAI | GPTBot | 생성 AI 기반 모델 학습에 쓸 수 있는 콘텐츠 수집 | 막으면 학습에 쓰지 말라는 신호 |
| OpenAI | OAI-SearchBot | ChatGPT 검색 기능에 사이트 노출 | 막으면 ChatGPT 검색 답에서 숨김(링크로는 보일 수 있음) |
| OpenAI | ChatGPT-User | 사용자가 질문할 때 페이지를 방문, 자동 크롤링 아님 | 사용자 요청형이라 robots.txt가 적용되지 않을 수 있다고 문서에 적힘 |
| Anthropic | ClaudeBot | 학습에 쓸 수 있는 공개 웹 콘텐츠 수집 | 막으면 향후 콘텐츠를 학습에서 제외 |
| Anthropic | Claude-SearchBot | 검색 결과 품질을 위한 크롤링 | 막으면 검색 색인에서 빠져 노출 감소 가능 |
| Anthropic | Claude-User | 사용자 질문 시 사이트 접근 | 막으면 사용자 요청 시 가져오지 못함 |
| Google | Google-Extended | 미래 Gemini 모델 학습·그라운딩 사용 통제 | 별도 User-agent 문자열 없는 robots.txt 토큰. 검색 포함·순위에는 영향 없다고 문서에 적힘 |
| Common Crawl | CCBot | 비영리 공개 크롤 데이터 수집 | `User-agent: CCBot` + `Disallow: /`로 차단 |
- **새 신호(문서 확인)**: Anthropic은 2026-10-30부터 기계가 읽는 "AI 학습 금지" 선호 신호를 인식하며, ClaudeBot을 명시한 robots.txt 규칙이 이 일반 설정보다 우선한다고 밝힌다. Google은 AIPREF 공유 학습 선호 신호(`user-agent: __usage_ai-training`)를 2027년 초 지원할 계획이라고 한다.
- **적용 시차**: OpenAI 문서는 검색 관련 변경이 robots.txt 갱신 후 약 24시간 걸릴 수 있다고 한다.
- **주의**: ① 같은 회사의 봇을 따로 정해야 한다(학습은 막고 검색은 허용 등) ② IP 차단은 robots.txt를 못 읽게 만들어 옵트아웃이 제대로 안 될 수 있다고 Anthropic이 경고(검색 요약) ③ 봇 이름을 사칭하는 크롤러가 있다 — Common Crawl은 역방향 DNS와 공개 IP 목록(JSON)으로 검증하라고 안내 ④ 이미 수집된 데이터는 소급 제거되지 않는다([Common Crawl 옵트아웃 등록부](#opt-out-registry-commoncrawl)).
- **관리 방법(제안)**: 목록을 표로 만들어 확인일·출처 URL을 적고, 분기마다 공식 문서를 다시 연다. 수집기가 읽은 robots.txt는 [스냅샷](#robots-txt-snapshot-hashing)으로 남긴다.

## 그림으로 보기
```mermaid
flowchart LR
  O["운영자"] --> T["학습용 봇"]
  O --> S["검색용 봇"]
  O --> U["사용자 요청 봇"]
  T --> RT["robots.txt로 개별 허용·차단"]
  S --> RT
  U --> RT
```
```mermaid
flowchart TD
  A["학습은 막고 검색은 허용"] --> B["GPTBot 차단, OAI-SearchBot 허용"]
  A --> C["ClaudeBot 차단, Claude-SearchBot 허용"]
```

## 예시
```
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: OAI-SearchBot
Allow: /
```
- 매체 사이트가 AI 검색 노출은 유지하고 학습 수집만 막고 싶을 때 위처럼 설정한다.
- 교육: 회사 홈페이지 robots.txt에서 어떤 AI 봇이 허용돼 있는지 점검표를 만들게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 학습용 봇 | 모델 학습 데이터 수집 |
| 검색용 봇 | 검색 색인·답변 출처 |
| 사용자 요청형 | 사용자가 시킬 때만 방문. robots.txt 적용이 다를 수 있음 |
| [TDMRep](#tdmrep-protocol) | 봇 이름 대신 권리 유보를 알리는 방식 |

## 더 읽을거리
- [OpenAI: Bots 문서](https://developers.openai.com/api/docs/bots) — GPTBot·OAI-SearchBot·ChatGPT-User.
- [Anthropic: crawlers 도움말](https://support.claude.com/en/articles/8896518-anthropic-crawlers) — ClaudeBot·Claude-User·Claude-SearchBot, 2026-10-30 신호.
- [Google: common crawlers](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) — Google-Extended.
- [Common Crawl: CCBot](https://commoncrawl.org/ccbot) — 차단·검증 방법.
