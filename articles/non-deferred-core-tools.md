# 핵심 도구 비지연 유지

> **자주 쓰는 3~5개 도구는 `defer_loading`을 끄고 항상 컨텍스트에 두어** 검색 없이 바로 호출하게 한다. 검색 도구 자체는 절대 지연하지 않는다.

## 쉽게 말하면
공구함에서 망치·드라이버는 손에 들고 있고, 드문 공구는 창고에서 찾아오는 것과 같다.

## 자세히
(Claude 도구 검색 문서 직접 확인.)
- 문서의 권고: **가장 자주 쓰는 3~5개 도구는 비지연**으로 둔다. 검색 없이 바로 호출 가능.
- 모든 도구를 지연하면 400 오류: "At least one tool must have defer_loading=false". 도구 검색 도구에 `defer_loading`을 붙이지 말 것.
- `defer_loading`은 **컨텍스트에 들어가는 것**을 제어할 뿐이며, 요청의 `tools`에는 지연 도구의 전체 정의도 매번 보내야 한다(서버가 검색·확장에 쓴다).
- 최적화 팁: 이름 접두어(`github_`, `slack_`)로 한 번에 묶어 검색, 설명에 사용자가 쓰는 키워드 포함, 시스템 프롬프트에 사용 가능한 도구 범주 안내, 어떤 도구가 발견되는지 모니터링.

## 그림으로 보기
```mermaid
flowchart TD
  T["전체 도구"] --> C["자주 쓰는 3~5개: 항상 로드"]
  T --> D["나머지: defer_loading true"]
  D --> S["검색으로 필요 시 로드"]
```

## 예시
`read_file`, `search_code`, `run_tests`는 상시, 나머지 외부 서비스 도구는 지연.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 비지연 | 항상 컨텍스트, 즉시 호출 |
| 지연 | 검색 후 로드 |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 2026-12-10 기준 직접 읽음.
