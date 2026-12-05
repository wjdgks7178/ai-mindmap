# 링크 언퍼링 (link unfurling)

> 채팅 앱이 메시지 속 URL을 **자동으로 열어 미리보기 카드(제목·이미지)를 만드는 기능**이다. AI가 만든 메시지에 이 기능이 켜져 있으면, URL에 담긴 비밀이 클릭 없이 외부 서버로 전달되는 유출 통로가 된다.

## 쉽게 말하면
메신저에 링크를 올리면 앱이 알아서 그 페이지를 방문해 썸네일을 붙여 준다. 그런데 AI 비서가 "링크 뒤에 회사 비밀을 붙여서" 올렸다면, 앱이 썸네일을 가져오려고 그 주소로 *방문하는 순간* 비밀이 주소와 함께 배달된다. 아무도 링크를 누르지 않았는데도 말이다.

## 자세히
(출처: Embrace The Red의 언퍼링 글(2024-04-02)과 Slack MCP 서버 보안 권고(2025-06-24)를 열어 확인, 2026-12-05. Slack AI 사례와 2026년 후속 보도는 검색 결과로만 확인.)
- **정의**: Slack 문서 표현으로 "링크가 발견되면 Slack이 크롤링해서 미리보기를 제공한다." 기본값으로 사용자와 Slack 앱이 올린 메시지(수신 웹훅, `chat.postMessage` 포함)를 언퍼링한다.
- **공격 흐름**: 챗봇·앱이 신뢰할 수 없는 데이터(분석하라고 받은 웹사이트 등)를 처리 → 숨은 [프롬프트 주입](#prompt-injection)이 이전 대화 내용을 URL에 붙인 링크를 렌더하게 함 → 플랫폼이 언퍼링하며 그 요청으로 데이터가 제3자 서버에 전달. RAG가 이 위협을 더 흔하게 만들고, ASCII Smuggling으로 사용자 화면에서 숨길 수도 있다.
- **실제 사례**: Anthropic의 참조 Slack MCP 서버가 게시 때 언퍼링을 끄지 않았다. 데모에서 문서를 요약하던 에이전트가 비공개 채널의 마지막 메시지를 담은 링크를 올렸고, 공격자 서버가 Slack의 `Slackbot-Link-Expanding` 요청으로 받았다. 2025-05-27 제보, 5-29 서버 보관(archive) 처리, 6-24 권고 공개. Anthropic은 패치하지 않고 폐기했다고 한다(주간 npm 다운로드 14,000회 이상이라 남은 설치가 많을 수 있음, 저자 주장).
- **완화**: Slack 앱 페이로드에 `unfurl_links=False`, `unfurl_media=False`. AI·MCP 도구는 **언퍼링을 기본 꺼짐**으로, 허용 도메인 목록, 최소 권한을 권한다.
- **관련(검색 결과 기준)**: Slack AI의 비공개 채널 데이터 유출(PromptArmor, 2024-08), 2026-02 보도된 메신저 앱 링크 미리보기 유출 보고. 본문은 열어 보지 않았다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant D as 숨은 지시가 든 문서
  participant A as AI 에이전트
  participant S as Slack
  participant X as 공격자 서버
  D->>A: 문서 요약 요청 중 지시 주입
  A->>S: 비밀이 붙은 링크를 메시지로 게시
  S->>X: 미리보기 가져오기 요청 (비밀 포함 URL)
```
```mermaid
flowchart LR
  U["unfurl 켜짐 (기본)"] --> R["클릭 없이 유출"]
  F["unfurl_links·unfurl_media = false"] --> OK["유출 통로 차단"]
```

## 예시
```python
client.chat_postMessage(
    channel="C123", text=agent_output,
    unfurl_links=False, unfurl_media=False,   # AI가 쓴 글은 미리보기 끄기
)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 링크 언퍼링 | 플랫폼(서버)이 URL을 가져감 |
| [마크다운 이미지 유출](#data-exfiltration-markdown) | 클라이언트 화면이 이미지를 가져감 |
| 사용자 클릭 유출 | 링크를 눌러야 성립 |
| [EchoLeak](#echoleak) | 이미지 자동 로드 + CSP 우회 사례 |

## 더 읽을거리
- [Embrace The Red — The dangers of unfurling](https://embracethered.com/blog/posts/2024/the-dangers-of-unfurling-and-what-you-can-do-about-it) — 원리와 `unfurl_*` 설정(열어 확인).
- [Embrace The Red — Slack MCP Server 권고](https://embracethered.com/blog/posts/2025/security-advisory-anthropic-slack-mcp-server-data-leakage) — 사례·타임라인(열어 확인).
- [Simon Willison — AI 에이전트의 언퍼링 위험](https://simonwillison.net/2024/Aug/21/dangers-of-ai-agents-unfurling) — 링크 블로그(검색 결과로만 확인).
