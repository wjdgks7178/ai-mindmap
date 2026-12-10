# MCP 툴셋 지연 설정

> MCP 커넥터로 가져온 도구는 개별 정의가 아니라 **`mcp_toolset` 항목의 `default_config` 또는 도구별 `configs`에 `defer_loading`을 설정**한다.

## 쉽게 말하면
외부 업체 카탈로그 전체를 한 번에 "필요할 때 펼쳐 보기"로 설정하는 것이다. 한 장씩 표시하지 않는다.

## 자세히
(Claude 도구 검색 문서 직접 확인. 세부 문법은 MCP 커넥터 문서에 있으며 이 글에서 읽지 못했다.)
- 문서: MCP 서버 도구에는 개별 도구 정의에 `defer_loading`을 두지 않고 `mcp_toolset` 항목의 `default_config`로 **서버 전체**에, 또는 `configs`로 **도구별**에 지정한다.
- 사용 시점: 여러 MCP 서버를 합쳐 200개 이상 도구가 있을 때 도구 검색이 유용하다. 다중 서버(GitHub·Slack·Sentry·Grafana·Splunk) 구성은 정의만으로 약 55k 토큰을 쓸 수 있고 도구 검색이 이를 85% 넘게 줄인다고 문서가 말한다.
- 도구 선택 정확도는 사용 가능한 도구가 30~50개를 넘으면 떨어진다는 설명도 있다.

## 그림으로 보기
```mermaid
flowchart TD
  M["mcp_toolset"] --> D["default_config: defer_loading true"]
  M --> C["configs: 특정 도구만 false"]
```

## 예시
자주 쓰는 `search`는 상시, 같은 서버의 나머지는 지연으로 설정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| default_config | 서버 전체 |
| configs | 도구별 |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 2026-12-10 기준 직접 읽음.
