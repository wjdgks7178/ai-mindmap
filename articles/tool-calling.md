# 도구 호출 (Tool calling)

> 도구 호출(함수 호출, tool use)은 **LLM이 직접 실행하지는 못하지만, "이 도구를 이 인자로 불러 달라"는 구조화된 요청을 내놓고, 앱이 실행한 결과를 돌려받아 답을 이어 가는 방식**이다.

## 쉽게 말하면
식당 주방장(LLM)은 가게 밖 날씨를 직접 못 본다. 그래서 쪽지에 "날씨 조회: 서울"이라 써서 홀 직원(앱)에게 주고, 직원이 알아 온 결과를 받아 요리(답변)에 반영한다.

## 자세히
(Anthropic 공식 "Tool use with Claude" 문서 직접 읽음, 2026-12-12. API 버전·모델명은 계속 바뀐다.)
- **왕복 구조(클라이언트 도구)**: ① 요청에 `tools`(이름·설명·`input_schema` JSON 스키마)를 담는다 ② 모델이 `stop_reason: "tool_use"`와 `tool_use` 블록(도구명·인자·id)을 반환 ③ **내 코드가** 실제 실행 ④ 결과를 `tool_result` 블록(`tool_use_id`로 연결)에 담아 다시 요청 ⑤ 모델이 결과로 최종 답.
- **클라이언트 도구 vs 서버 도구**: 클라이언트 도구(내가 정의한 것, Anthropic 스키마의 `bash`·`text_editor` 등)는 내 앱에서 실행. 서버 도구(`web_search`·`web_fetch`·`code_execution`·`tool_search`)는 **Anthropic 인프라에서** 실행되어 결과가 응답에 바로 들어온다.
- **언제 부르나**: 기본 `tool_choice: auto`에서는 모델이 매 턴 호출 여부를 판단한다. 시스템 프롬프트로 성향을 조절(도구 우선 조사 등)하거나 `tool_choice`로 강제할 수 있다. `strict: true`는 호출이 스키마와 정확히 일치하게 한다. 필수 인자가 빠지면 모델이 되묻거나 값을 추정할 수 있다(보장 안 됨).
- **비용**: 도구 정의·`tool_use`·`tool_result`가 모두 입력/출력 토큰이다. 도구를 쓰면 자동 포함되는 시스템 프롬프트가 모델별로 약 286~675토큰 추가된다(표 기준, 2026-12). 서버 도구는 추가 사용료가 붙는다.
- 이 패턴이 [ReAct](#react-prompting)의 행동 단계를 API로 구현한 것이고, [에이전트형 검색](#agentic-retrieval)의 기반이다. 도구 수천 개는 tool search로 필요할 때만 로드한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant A as 내 앱
  participant M as LLM
  U->>A: 서울 날씨는?
  A->>M: 질문 + tools 정의
  M-->>A: tool_use get_weather(서울)
  A->>A: 실제 날씨 API 실행
  A->>M: tool_result 15도 흐림
  M-->>U: 서울은 15도, 흐립니다
```
```mermaid
flowchart LR
  C["클라이언트 도구: 내 앱이 실행"] --- S["서버 도구: Anthropic이 실행"]
```

## 예시
```python
tools=[{"name":"get_weather","description":"도시의 현재 날씨",
 "input_schema":{"type":"object","properties":{"location":{"type":"string"}},"required":["location"]}}]
```
도구 설명을 구체적으로 써야 모델이 올바른 때에 부른다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 호출 | 구조화된 호출 요청, 실행은 앱/서버 |
| [ReAct](#react-prompting) | 추론+행동을 번갈아 하는 프롬프트 패턴 |
| 코드 실행 도구 | 샌드박스에서 코드를 직접 실행하는 서버 도구 |
| MCP | 도구를 표준 프로토콜로 연결 |

## 더 읽을거리
- [Tool use with Claude — Anthropic 문서](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) — 왕복 구조·서버 도구·비용, 직접 읽음.
