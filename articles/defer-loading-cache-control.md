# defer_loading과 캐시

> `defer_loading: true`인 도구에는 **`cache_control`을 붙일 수 없다**(400 오류). 캐시 중단점은 비지연 도구에 둔다.

## 쉽게 말하면
창고에 있는 물건에는 "즉시 꺼낼 수 있는 선반 표시"를 붙일 수 없다. 표시는 선반 위 물건에만 붙인다.

## 자세히
(Claude 도구 검색 문서 직접 확인.)
- 문서: `defer_loading: true`인 도구는 `cache_control`을 함께 가질 수 없고 API가 400을 반환한다. **캐시 중단점은 비지연 도구에** 둔다.
- API는 지연 도구를 **시스템 프롬프트 접두사에서 제외**하고, 검색에서 발견되면 `tool_reference`를 대화 중간에 추가한 뒤 전체 정의로 확장한다. 이 설계가 프롬프트 캐싱을 보존한다고 문서가 설명하며 자세한 내용은 "도구 사용과 프롬프트 캐싱" 문서로 안내한다(이 글에서 그 문서는 읽지 못했다).
- 엄격 모드(strict)의 문법은 전체 도구 목록으로 만들어지므로 `defer_loading`을 써도 문법 재컴파일이 일어나지 않는다([문법 컴파일 지연](#grammar-compile-latency)).

## 그림으로 보기
```mermaid
flowchart LR
  N["비지연 도구 + cache_control"] --> OK["캐시 접두사에 포함"]
  D["지연 도구"] --> X["cache_control 불가 → 400"]
```

## 예시
캐시 중단점을 마지막 비지연 도구에 두고 지연 도구 목록 변경은 캐시를 깨지 않게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 비지연 도구 | cache_control 가능 |
| 지연 도구 | 불가 |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 2026-12-10 기준 직접 읽음.
- [Claude Docs: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — 직접 읽음.
