# defer_loading

> 도구 정의에 `defer_loading: true`를 붙이면 그 도구는 **처음부터 컨텍스트에 올리지 않고, Claude가 검색으로 찾아낼 때만 로드**된다. 도구가 수백 개여도 컨텍스트를 작게 유지하는 핵심 설정이다.

## 쉽게 말하면
도서관 사서가 책상 위에 책 수천 권을 다 올려 두지 않고, 자주 쓰는 3~5권만 놓고 나머지는 서고에 둔 채 **필요할 때 찾아다 주는** 것이다. 서고 목록(전체 도구 정의)은 서버가 가지고 있다.

## 자세히
(출처: Claude API 문서 "Tool search tool"을 열어 확인, 2026-12-03. 모델·버전 이름과 한도는 바뀔 수 있다.)
- **동작**: 요청의 `tools` 배열에 **모든 도구 정의**를 보내되, 처음에 올리지 않을 도구에 `defer_loading: true`를 붙인다. 초기 컨텍스트에는 tool search 도구와 지연 로드하지 않은 도구만 있다. Claude가 검색하면 API가 `tool_reference` 블록으로 결과를 주고 자동으로 전체 정의로 확장한다.
- **중요한 점**: `defer_loading`은 **컨텍스트에 들어가는 것**을 제어할 뿐, **요청에 보내는 것**을 줄이지 않는다. 지연 도구도 매 요청마다 정의 전체를 보내야 서버가 검색·확장할 수 있다.
- **규칙**: 최소 한 개(보통 tool search 도구)는 지연하지 않아야 한다(전부 지연하면 400 오류). **tool search 도구 자체에는 절대 붙이지 않는다.** 자주 쓰는 도구 **3~5개는 지연하지 않아** 검색 없이 바로 쓰게 한다. 지연 도구에는 `cache_control`을 달 수 없다(캐시 지점은 비지연 도구에). 요청당 지연 도구는 최대 10,000개.
- **MCP**: MCP 커넥터를 쓰면 도구별이 아니라 `mcp_toolset`의 `default_config`나 도구별 `configs`에 설정한다.
- **효과(문서 수치)**: 다중 서버 설정(GitHub·Slack·Sentry·Grafana·Splunk)은 정의만으로 약 5.5만 토큰을 쓸 수 있고, tool search는 보통 **85% 이상 줄이며** 요청당 3~5개 도구만 로드한다. 도구가 30~50개를 넘으면 선택 정확도가 떨어지는데 검색으로 완화된다.
- **프롬프트 캐시**: 지연 도구는 시스템 프롬프트 접두부에서 빠지므로 도구를 발견해도 캐시가 깨지지 않도록 설계됐다(자세한 건 캐시 문서).

## 그림으로 보기
```mermaid
flowchart TD
  A["tools 배열: 전체 정의 전송"] --> B["컨텍스트에는<br/>tool search + 비지연 도구만"]
  B --> C["Claude가 검색"]
  C --> D["tool_reference 반환"]
  D --> E["API가 전체 정의로 확장"]
  E --> F["Claude가 도구 호출"]
```
```mermaid
flowchart LR
  X["지연 안 함"] --> X1["처음부터 컨텍스트 상주"]
  Y["defer_loading: true"] --> Y1["발견될 때만 로드"]
```

## 예시
```json
{"name":"get_weather","description":"Get the weather at a specific location",
 "input_schema":{"type":"object","properties":{"location":{"type":"string"}},"required":["location"]},
 "defer_loading": true}
```
같은 `tools` 배열에 `{"type":"tool_search_tool_regex_20251119","name":"tool_search_tool_regex"}`를 포함하고, 가장 자주 쓰는 도구 3~5개는 `defer_loading`을 생략한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| defer_loading | 컨텍스트 로드 시점을 미룸(전송량은 그대로) |
| 도구 수 줄이기 | 아예 도구를 제공하지 않음 |
| [도구 검색(tool search)](#tool-search) | 지연 도구를 찾아 주는 기능 |
| [Just-in-time 컨텍스트](#just-in-time-context) | 원칙. defer_loading은 그 구현 |
| [BM25 검색](#bm25-search) | 검색 방식의 하나 |

## 더 읽을거리
- [Tool search tool (Claude API)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — defer_loading 규칙, 한도, 권장 사용 시점(열어서 확인).
