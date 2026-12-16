# 언퍼링 기본 끄기 원칙

> AI 에이전트가 메신저에 올리는 메시지는 **링크 미리보기(unfurl)를 기본으로 꺼 두는** 보안 원칙. 미리보기가 URL을 자동으로 열어 보기 때문에 클릭 없이 데이터가 새어 나갈 수 있다.

## 쉽게 말하면
편지에 "이 주소를 확인해 보세요"라고 쓰면 받는 사람이 안 눌러도 우편 시스템이 알아서 그 주소로 가 사진을 찍어 오는 상황이다. 주소 끝에 비밀 정보가 적혀 있으면 사진 찍으러 가는 순간 그 정보가 공격자 서버에 전달된다.

## 자세히
- 공격 원리(Simon Willison 글 2024-08-21, Johann Rehberger 연구 소개): 개인 데이터에 접근하는 챗봇이 프롬프트 인젝션에 걸리면, 공격자 서버의 URL(쿼리에 비밀 데이터를 담음)을 채팅에 붙이게 만들 수 있다. 언퍼링이 그 링크를 가져오면서 **데이터가 URL로 유출**된다.
- 사용자가 클릭해야 하는 마크다운 링크 공격(Slack AI, 2024-08, PromptArmor)과 달리, 미리보기가 있으면 **클릭이 필요 없다(zero-click)**. The Register(2026-02-10)가 인용한 PromptArmor 설명: 링크 미리보기가 있는 에이전트 시스템에서는 에이전트가 응답하는 즉시 유출이 일어날 수 있다.
- 기본 완화책: Slack 메시지 API로 올리는 앱은 `"unfurl_links": false`, `"unfurl_media": false`를 보내 언퍼링을 끈다(Willison 글에서 확인). 에이전트가 동작하는 채널은 미리보기를 끄고, 게시 전에 출력 속 URL을 필터링한다.
- 한계: 메신저 쪽 설정이 필요하며, PromptArmor는 채널별로 "LLM-안전 채널" 같은 미리보기 구성을 요청했다. 현재 Slack 문서를 직접 확인한 것은 아니다.
- 원칙의 이름: "기본 거부(default deny)" — 필요할 때만 허용한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 공격자
  participant 에이전트
  participant 메신저
  공격자->>에이전트: 숨은 지시(프롬프트 인젝션)
  에이전트->>메신저: 메시지 + 공격자URL?비밀=...
  메신저->>공격자: 미리보기가 URL 접속 → 유출
  Note over 메신저: unfurl 끔 → 접속 안 함
```

## 예시
```python
slack.chat_postMessage(channel=ch, text=reply,
                       unfurl_links=False, unfurl_media=False)
```
- 에이전트가 쓰는 채널을 별도로 만들고 미리보기를 끈다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 언퍼링 | 서버가 링크를 자동으로 가져옴 → 클릭 없는 유출 |
| 클릭 유출 | 사람이 링크를 눌러야 유출 |
| 외부 이미지 차단 | 마크다운 이미지로도 같은 유출 가능 |

## 더 읽을거리
- [Simon Willison — dangers of AI agents unfurling](https://simonwillison.net/2024/Aug/21/dangers-of-ai-agents-unfurling) — 공격과 완화 요약.
- [The Register (2026-02-10)](https://www.theregister.com/2026/02/10/ai_agents_messaging_apps_data_leak/) — 에이전트 링크 미리보기 유출 보도(검색 결과 제목·인용으로만 확인).
