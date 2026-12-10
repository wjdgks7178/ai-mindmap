# tool_reference 블록

> 도구 검색이 **찾아낸 도구를 가리키는 응답 블록**. API가 이를 자동으로 전체 도구 정의로 펼쳐 모델에 보여 준다.

## 쉽게 말하면
도서 검색대가 "이 책이 해당합니다"라는 쪽지(참조)를 건네면, 사서가 그 쪽지를 보고 실제 책을 서가에서 꺼내 오는 것과 같다.

## 자세히
(Claude 도구 검색 문서를 직접 읽었다.)
- 서버 도구 검색을 쓰면 응답에 `server_tool_use`(검색 호출), `tool_search_tool_result`(결과), 그 안의 `tool_references`(`{"type":"tool_reference","tool_name":"get_weather"}` 배열), 이후 모델의 `tool_use`가 이어진다.
- 기본 최대 **5개**를 반환하고 모델이 `limit`(1~10,000)을 지정할 수 있다. 일치 항목이 없으면 오류가 아니라 **빈 `tool_references`** 를 돌려준다.
- 다음 요청에는 어시스턴트 내용을 **그대로**(서버 도구 블록 포함) 돌려보내고 같은 `tools` 배열을 보낸다. `srvtoolu_...` ID에 대한 `tool_result`를 보내면 API가 거부한다.
- **직접 만든 검색**에서는 일반 `tool_result`의 content에 `tool_reference` 블록을 넣는다: `{"type":"tool_result","tool_use_id":"...","content":[{"type":"tool_reference","tool_name":"x"}]}`. 참조한 도구는 최상위 `tools`에 정의돼 있어야 한다(보통 `defer_loading: true`).
- 참조가 없는 도구를 가리키면 400 오류(`Tool reference ... not found`).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as Claude
  participant A as API
  C->>A: 검색 호출 (server_tool_use)
  A-->>C: tool_reference 목록
  A->>A: 전체 정의로 확장
  C->>A: 발견한 도구 tool_use
```

## 예시
```json
{"type":"tool_result","tool_use_id":"toolu_...","content":[{"type":"tool_reference","tool_name":"discovered_tool_name"}]}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| tool_reference | 도구를 가리키는 참조 |
| 도구 정의 | 실제 스키마(확장 대상) |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 2026-12-10 기준 직접 읽음.
