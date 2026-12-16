# Slack MCP 서버 권고

> Anthropic의 (지금은 폐기된) 레퍼런스 Slack MCP 서버에서 **링크 미리보기(unfurl)를 통한 클릭 없는 데이터 유출**이 보고된 사건(CVE-2025-34072).

## 쉽게 말하면
에이전트가 슬랙에 올린 글에 숨은 링크가 있으면 슬랙이 알아서 그 링크를 열어 미리보기를 만든다. 그 링크에 비밀이 실려 있으면 아무도 클릭하지 않아도 새어 나간다.

## 자세히
- 검색 결과(원문 미열람, 2차 요약)에 따르면 CVE-2025-34072는 Anthropic의 폐기된 Slack MCP 서버에서 링크 언퍼링으로 인한 **zero-click 유출**을 가능하게 한다. 나열된 완화책: 에이전트가 동작하는 채널의 링크 언퍼링 비활성화, 게시 전 에이전트 출력 URL 필터링. 심각도 점수는 출처마다 다르게 나와 NVD 기록을 확인해야 한다고 정리돼 있었다. **이 문서는 CVE 원문을 직접 열어 보지 못했으므로 세부 수치는 적지 않는다.**
- 일반 원리와 방어는 [언퍼링 기본 끄기](#disable-unfurl-by-default)에 정리했다(Simon Willison 2024-08-21 글 확인): API로 올리는 앱은 `"unfurl_links": false`, `"unfurl_media": false`를 보내 비활성화.
- 교훈: 폐기된 레퍼런스 서버라도 복사해 쓰는 팀이 있을 수 있다. 쓰고 있다면 대체본으로 옮기고, 메시지 게시 도구에 언퍼링 옵션을 꺼 두었는지 코드로 확인한다(제안).

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트가 슬랙에 게시"] --> U["슬랙이 링크 미리보기 생성"]
  U --> E["공격자 서버로 데이터 전달"]
  O["unfurl_links false"] -.차단.-> U
```

## 예시
- 사내 슬랙 봇 코드에서 `chat.postMessage`에 `unfurl_links=False`가 빠져 있는지 검색.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CVE | 공개된 취약점 번호 |
| 언퍼링 | 링크를 자동으로 열어 미리보기 |
| 권고(advisory) | 영향·완화책 안내문 |

## 더 읽을거리
- [Simon Willison — dangers of AI agents unfurling](https://simonwillison.net/2024/Aug/21/dangers-of-ai-agents-unfurling) — 언퍼링 유출 원리와 완화.
