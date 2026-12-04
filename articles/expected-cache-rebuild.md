# 압축 후 캐시 재구성

> Claude Code가 압축(compaction)이나 오래된 도구 결과 정리로 대화를 스스로 다시 쓰면 프롬프트 캐시가 한 번 무효화되어 전체를 다시 처리하는데, 이를 "예상된 재구성(expected rebuild)"으로 따로 센다.

## 쉽게 말하면
이삿짐을 줄이려고 짐을 다시 싸는 날은 한 번은 정리하느라 시간이 든다. 압축 직후의 요청이 느리고 비싼 이유도 같다. 문제가 아니라 의도된 비용이다. 그 뒤로는 줄어든 짐 덕분에 가볍다.

## 자세히
(출처: Claude Code 비용 관리 문서의 `/usage` 프롬프트 캐시 통계 설명을 열어 확인, 2026-12-04. 캐시 통계 줄은 Claude Code v2.1.251 이상이 필요하다고 문서에 적혀 있다.)
- **캐시 통계 줄**: 메인 대화의 첫 API 응답 뒤 `/usage`의 Session 블록에 `Prompt cache (main)` 줄이 추가되어 요청 수, 캐시에서 제공된 입력 토큰 비율, 미스 횟수, 따뜻한(warm)/차가운(cold) 상태를 요약한다. 예시: `14 requests · 91% of input tokens from cache · 2 misses … · 1 expected rebuild (compaction or tool-result clearing) · warm (1h TTL, …)`.
- **미스(miss)**: 캐시가 이미 갖고 있던 내용을 다시 처리한 요청. 원인을 식별하면 `likely cause: tool definitions changed`처럼 표시된다(v2.1.260+).
- **예상된 재구성**: Claude Code가 방금 압축하거나 오래된 도구 결과를 지워 대화를 직접 다시 썼다면, 그 미스를 일반 미스가 아니라 expected rebuild로 센다. 하나 이상 발생했을 때만 줄에 나타난다.
- **압축 자체의 비용**: 문서는 `/compact`가 요약할 대화를 읽으므로 큰 컨텍스트의 압축은 그 자체로 큰 요청이라고 한다. 새로 시작하고 싶으면 `/clear`는 비용이 들지 않는다.
- **구분의 의미**: 예상된 재구성은 정상이고, 예상 밖 미스(도구 정의 변경, 휴식 후 캐시 만료)가 반복되면 설정·습관을 점검한다([캐시 수명 초과 미스](#cache-lifetime-miss)).
- **범위**: 메인 대화만 집계하고 서브에이전트는 제외, `/clear`가 이 통계를 초기화한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["압축 또는 도구 결과 정리"] --> W["대화 다시 쓰기"]
  W --> M["다음 요청: 캐시 미스"]
  M --> E["expected rebuild로 계수"]
```
```mermaid
flowchart LR
  U["예상 밖 미스: 도구 정의 변경·휴식 후"] --> D["원인 점검 필요"]
  E2["예상된 재구성"] --> OK["정상 비용"]
```

## 예시
`/usage`에 `1 expected rebuild`와 `2 misses (last 6m ago, 310.2k tokens re-cached)`가 보이면, 압축 1회와 별도의 미스 2회다. 후자의 `likely cause`를 확인해 MCP 서버 추가·변경 같은 원인을 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| expected rebuild | 압축·정리로 인한 의도된 미스 |
| 일반 미스 | 캐시가 있어야 할 때 없었던 경우 |
| [캐시 수명 초과 미스](#cache-lifetime-miss) | 휴식 후 만료로 생기는 미스 |
| [Compact instructions 절](#compact-instructions-claude-md) | 압축 내용을 통제 |

## 더 읽을거리
- [Manage costs effectively (Claude Code)](https://code.claude.com/docs/en/costs) — Prompt cache statistics, expected rebuilds(열어서 확인).
