# Regex 도구 검색

> 도구 검색의 **regex 변형**은 모델이 **Python `re.search()` 패턴**을 만들어 도구 이름·설명·인자를 검색한다. 대소문자는 구분하지 않고 패턴은 최대 200자다.

## 쉽게 말하면
서류함에서 "weather가 들어간 파일 전부" 같은 규칙으로 찾는 것이다. 자연어 질문이 아니라 패턴이다.

## 자세히
(Claude 도구 검색 문서 직접 확인.)
- 도구 타입: `tool_search_tool_regex_20251119`. 이름·설명·인자 이름·인자 설명을 검색.
- 예: `"weather"`, `"get_.*_data"`(`get_user_data`, `get_weather_data`), `"database.*query|query.*database"`(순서 무관).
- 패턴이 잘못되면 200 응답 본문에 `invalid_tool_input` 오류가 담긴다.
- 못 찾으면: 이름·설명·인자 설명을 확인하고 `re.search(r"pattern", "tool_name", re.IGNORECASE)`로 직접 시험한다. 모델은 `".*weather.*"` 같은 넓은 패턴을 쓴다. 설명에 흔한 키워드를 넣으면 발견성이 오른다.

## 그림으로 보기
```mermaid
flowchart LR
  P["패턴: get_.*_data"] --> M["도구 이름·설명·인자 매칭"]
  M --> R["tool_reference 반환"]
```

## 예시
도구 이름을 `github_create_issue`처럼 접두어로 통일하면 `github_` 한 패턴으로 묶어 찾는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| regex | 패턴 검색 |
| [BM25](#bm25-search) | 자연어 검색, 500자 |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 2026-12-10 기준 직접 읽음.
