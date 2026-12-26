# 웹 검색 도구

> Claude API에서 모델이 최신 웹 정보를 검색해 출처 인용과 함께 답하게 하는 Anthropic 실행형(서버) 도구. 요청의 `tools`에 넣으면 API가 검색을 대신 실행하고 결과를 모델에 준다.

## 쉽게 말하면
시험을 보는 학생에게 "필요하면 인터넷 검색해도 돼. 단, 출처를 적어"라고 허락하는 것과 같다. 학생(모델)이 검색이 필요하다고 판단하면 검색대행(Anthropic 서버)이 결과를 가져다주고, 학생은 읽은 뒤 각주를 달아 답한다. 검색할 때마다 건당 요금이 붙는다.

## 자세히
(확인: Claude Platform 문서 "Web search tool"(2026-12 열람, 1차 출처). 날짜·버전·가격은 바뀔 수 있다.)
- **작동 순서**: ① 프롬프트를 보고 모델이 검색할지 결정 ② API가 검색을 실행해 결과를 제공(한 요청에서 여러 번 반복 가능) ③ 턴의 끝에 **인용 포함 최종 답**. 현재성이 필요한 요청(최근 뉴스, 가격·점수, 바뀌었을 수 있는 정보, 명시적 검색 요청)에서 검색하고 안정된 지식·창작·이미 준 내용 분석·인사에는 검색하지 않는다. 시스템 프롬프트로 검색 성향을 조절하고 `max_uses`로 상한을 둔다.
- **버전 3종**: `web_search_20250305`(기본), `web_search_20260209`(**동적 필터링** 추가), `web_search_20260318`(에이전트 워크플로용 **응답 포함 제어** 추가).
- **동적 필터링**: 기본 검색은 결과 전체가 컨텍스트에 들어가 불필요한 내용이 많다. 20260209 이후는 모델이 **코드를 짜서 결과를 먼저 걸러** 필요한 것만 컨텍스트에 보낸다(토큰 절감). 코드 실행 도구 안에서 실행되며 API가 필요한 코드 실행을 자동으로 마련하고 코드 실행 호출 자체에 추가 요금은 없다. 직접 호출하려면 `allowed_callers: ["direct"]`. 동적 필터링은 4.6 이후 모델에서 가능. 이 버전은 기본값으로 레거시 ZDR·HIPAA 준비 대상에서 빠진다.
- **도구 정의 옵션**: `max_uses`(단일 사실 질의는 보통 1~3회, 비교·다개체 조사는 10회 이상 가능, 실패한 검색도 한도에 셈), `allowed_domains` 또는 `blocked_domains`(**둘 중 하나만**, 둘 다면 400), `user_location`(approximate, 도시·지역·국가·시간대 중 최소 하나), `allowed_callers`, `response_inclusion`(`"excluded"`로 코드 실행이 소비한 검색 블록을 응답에서 제외, 토큰 사용에는 영향 없음).
- **응답 구성**: 검색 결정 텍스트 → `server_tool_use`(질의) → `web_search_tool_result`(url, title, `page_age`, **`encrypted_content`**) → 인용이 달린 답. 다중 턴에서는 이전 응답 블록을 **그대로** 돌려보내야 하며 `encrypted_content`가 없거나 바뀌면 400. 인용은 항상 켜져 있고 `cited_text`는 최대 150자이며 인용 필드는 토큰에 안 셈. 최종 사용자에게 직접 보일 때는 출처 표시가 요구된다.
- **오류**: 속도 제한 등은 HTTP 200 안의 `web_search_tool_result_error`로 온다(`too_many_requests`, `invalid_tool_input`, `max_uses_exceeded`, `query_too_long`, `request_too_large`, `unavailable`). 장시간 턴은 `stop_reason: "pause_turn"`으로 멈추며 그대로 돌려보내 이어간다. 조직 관리자가 비활성화하면 400.
- **가격**: Claude API에서 **1,000회 검색당 $10**, 별도로 토큰 비용. 검색 결과는 입력 토큰으로 센다. 실패한 검색은 청구하지 않는다. Batch API에서도 같은 가격이며 조직별 제한이 있다.
- **관련 위험**: 검색 결과는 외부 데이터이므로 [프롬프트 인젝션](#prompt-injection)의 경로가 된다(해석).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant M as 모델
  participant S as Anthropic 서버
  U->>M: 질문
  M->>S: web_search(질의)
  S-->>M: 검색 결과(필터링 선택)
  M-->>U: 인용 포함 답
```
```mermaid
flowchart TD
  V["도구 버전"] --> V1["20250305: 기본"]
  V --> V2["20260209: 동적 필터링"]
  V --> V3["20260318: 응답 포함 제어"]
```

## 예시
```json
{"type":"web_search_20260318","name":"web_search",
 "max_uses":5,"allowed_domains":["docs.anthropic.com"]}
```
"현재 AAPL과 GOOGL 가격으로 어느 쪽 P/E가 낮은지 비교해 줘"처럼 최신 값과 계산이 섞인 질문을 하면, 검색 후 코드로 계산하고 인용을 붙여 답한다(문서의 예를 요약).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 웹 검색 도구 | 검색어로 결과 목록을 가져옴(서버 실행) |
| 웹 가져오기(web fetch) 도구 | 특정 URL 내용을 읽어 옴 |
| [서버 도구](#server-tools) | Anthropic이 실행하는 도구의 상위 개념 |
| [도구 검색](#tool-search) | 많은 도구 중 필요한 도구를 찾는 일 |

## 더 읽을거리
- [Web search tool (Claude Platform 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) — 버전·옵션·응답·가격(직접 읽음, 1차 출처).
