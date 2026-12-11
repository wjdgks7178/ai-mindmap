# 사용자 요청 방문 봇

> 사용자 요청 방문 봇(user-initiated fetch bot)은 **자동으로 웹을 훑는 크롤러가 아니라, 사용자가 AI에게 질문하거나 링크를 열라고 시킬 때 그 요청을 처리하려고 페이지를 방문하는 봇**이다. 대표적으로 OpenAI의 ChatGPT-User와 Anthropic의 Claude-User가 있다.

## 쉽게 말하면
도서관에서 사서가 서가를 순회하며 책을 모으는 일(크롤러)과, 손님이 "이 책 좀 펼쳐서 읽어 줘"라고 해서 한 권을 펼치는 일(사용자 요청 방문)은 다르다. 후자는 손님의 요청에 따른 일회성 방문이라 서가 출입 규칙이 다르게 적용될 수 있다.

## 자세히
(OpenAI 봇 문서, Anthropic 크롤러 안내 페이지 직접 읽음, 2026-12-11. 정책은 회사마다·시점마다 바뀔 수 있으니 현재 문서를 확인할 것.)
- **OpenAI의 세 봇**: **OAI-SearchBot**(ChatGPT 검색 기능에 사이트를 노출), **GPTBot**(기반 모델 학습에 쓰일 수 있는 콘텐츠 수집), **ChatGPT-User**(ChatGPT와 사용자 지정 GPT에서 사용자가 시작한 동작: 질문 답을 위해 페이지 방문, GPT Actions). 문서는 "ChatGPT-User는 웹을 자동으로 크롤링하는 데 쓰이지 않는다"고 밝히고, **사용자가 시작하는 동작이므로 robots.txt 규칙이 적용되지 않을 수 있다**고 말한다. 또한 ChatGPT-User는 검색 노출 여부를 결정하지 않으므로 그 용도는 OAI-SearchBot이 맡는다.
- **Anthropic의 세 봇**: **ClaudeBot**(학습에 쓰일 수 있는 수집), **Claude-User**(개별 사용자가 Claude에 질문할 때 사이트에 접근), **Claude-SearchBot**(검색 결과 품질 개선을 위해 탐색). Claude-User를 막으면 사용자 지시 웹 검색에서 노출이 줄 수 있다고 안내한다. Anthropic은 봇들이 robots.txt의 "크롤 금지" 신호를 따르고 CAPTCHA 같은 우회 방지 기술을 우회하지 않는다고 설명한다.
- **차이 정리**: 학습 수집(GPTBot·ClaudeBot) ≠ 검색 색인(OAI-SearchBot·Claude-SearchBot) ≠ 사용자 요청 방문(ChatGPT-User·Claude-User). 사이트 운영자는 목적별로 허용·차단을 따로 정한다. 예: 학습은 막고 검색 노출은 허용.
- **정책 차이 주의**: OpenAI 문서는 robots.txt가 사용자 요청 방문에는 적용되지 않을 수 있다고 하지만, Anthropic 안내는 Claude-User 차단이 사용자 요청의 접근을 막는다고 설명한다. 회사별 문서를 각각 확인해야 한다.
- **교육 포인트**: "AI가 내 사이트를 방문했다"는 말에는 세 종류가 섞여 있다. 로그의 User-Agent 이름으로 목적을 구분한다.
- **한계**: User-Agent는 위조될 수 있으므로 중요한 판단은 [IP 공개 목록](#crawler-ip-allowlist)과 함께 검증한다.

## 그림으로 보기
```mermaid
flowchart TD
  V["AI 회사의 웹 방문"] --> T["학습 수집<br/>GPTBot·ClaudeBot"]
  V --> S["검색 색인<br/>OAI-SearchBot·Claude-SearchBot"]
  V --> U["사용자 요청 방문<br/>ChatGPT-User·Claude-User"]
```
```mermaid
sequenceDiagram
  participant H as 사용자
  participant A as AI 서비스
  participant W as 웹사이트
  H->>A: 이 링크 요약해 줘
  A->>W: 사용자 요청 방문 봇이 페이지 요청
  W-->>A: 페이지 내용
  A-->>H: 요약
```

## 예시
- robots.txt 예: `User-agent: GPTBot` / `Disallow: /`(학습 수집 거부)와 `User-agent: OAI-SearchBot` / `Allow: /`(검색 노출 허용)를 따로 지정.
- 서버 로그에서 `ChatGPT-User` 요청을 보면 크롤링이 아니라 누군가 챗봇에 이 페이지를 물어본 신호로 해석.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사용자 요청 방문 봇 | 사용자 질문 처리용 일회성 방문 |
| 학습 크롤러 | 학습 데이터 수집용 자동 수집 |
| 검색 봇 | 검색 색인·노출용 |
| [robots.txt](#robots-not-authorization) | 요청 규칙이지 접근 권한이 아님 |

## 더 읽을거리
- [OpenAI 봇 문서](https://developers.openai.com/api/docs/bots) — 세 봇의 목적과 robots.txt 적용, 직접 읽음.
- [Anthropic: 웹 크롤링과 차단 방법](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — ClaudeBot·Claude-User·Claude-SearchBot, 직접 읽음.
