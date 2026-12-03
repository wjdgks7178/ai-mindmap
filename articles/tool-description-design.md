# 도구 설명 작성법

> 에이전트가 도구를 **언제·어떻게** 쓸지 결정하는 근거는 도구의 이름·설명·파라미터 설명뿐이다. 이를 신입 사원에게 업무 시스템을 설명하듯 명확하게 쓰는 것이 도구 설계에서 가장 싸고 효과 큰 개선이다.

## 쉽게 말하면
새 동료에게 "이 버튼 눌러"라고만 하면 헤맨다. "고객 이메일로 주문을 검색할 때 쓰고, 최대 5건까지 돌려준다, 이메일 형식은 이렇다"까지 적어 주면 첫날부터 정확히 쓴다. 모델은 매번 그 첫날 신입이다.

## 자세히
(출처: Anthropic Engineering "Writing tools for agents" 원문을 열어 확인, 2026-12-03. 수치는 글의 예시값.)
- **도구를 신중히 고른다**: API 엔드포인트마다 도구를 만들지 말고 영향 큰 업무 흐름 몇 개만. `list_contacts`(전부 나열)보다 `search_contacts`, 여러 단계를 묶은 `schedule_event`가 낫다. 기능이 겹치는 도구는 헷갈리게 한다.
- **이름 공간(namespacing)**: 서비스·자원별 접두어(`asana_projects_search`). 접두어/접미어 방식이 성능에 영향을 줄 수 있으니 시험한다.
- **설명은 신입에게 설명하듯**: 암묵적 맥락(전문 용어, 데이터 형식, 도구 간 관계)을 명시하고, 모호한 `user` 대신 `user_id`처럼 **분명한 파라미터 이름**을 쓴다. 글은 작은 설명 수정이 큰 효과를 낸다고 한다 — 도구 설명을 다듬어 Claude Sonnet 3.5가 SWE-bench Verified에서 당시 최고 성능에 도달했고, 웹 검색 도구가 검색어에 "2025"를 덧붙이던 문제도 설명 개선으로 고쳤다.
- **의미 있는 응답**: UUID·내부 ID보다 사람이 읽는 이름. `response_format`(concise/detailed) 같은 선택지를 주면 에이전트가 상세도를 고른다(예시에서 concise가 약 1/3 토큰: 72 대 206).
- **토큰 절약**: 페이지네이션·필터·절단과 합리적 기본값. Claude Code는 도구 응답을 기본 25,000토큰으로 제한. 오류 메시지는 **구체적이고 다음 행동을 알려 주게**.
- **개선 방법**: 실제 업무 같은 다단계 과제로 평가 → 정확도·시간·호출 수·토큰·오류를 기록 → 대화 기록을 읽어 불필요한 호출이 많으면 페이지네이션 조정, 잘못된 파라미터 오류가 많으면 설명을 보강. 기록을 Claude Code에 넣어 도구를 개선시키되 별도 테스트셋으로 과적합을 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  D["도구 설명"] --> W["언제 쓰나"]
  D --> P["파라미터 의미·형식·예시"]
  D --> R["반환값 형태·상세도"]
  D --> N["이름 공간·겹치는 도구 구분"]
```
```mermaid
flowchart LR
  A["평가 과제 실행"] --> T["기록 분석"]
  T --> E{"증상"}
  E -->|"잘못된 인자 오류"| S1["설명·인자명 보강"]
  E -->|"중복 호출"| S2["페이지네이션·기본값 조정"]
  S1 --> A
  S2 --> A
```

## 예시
나쁜 예: `description: "주문 검색"`, 인자 `q`.
좋은 예:
```json
{"name":"orders_search",
 "description":"고객 이메일로 주문을 검색한다. 이메일을 모르면 먼저 customers_search를 쓴다. 최근 순 최대 limit건(기본 5)을 반환한다.",
 "input_schema":{"properties":{
   "customer_email":{"type":"string","description":"정확한 이메일, 예: kim@example.com"},
   "response_format":{"enum":["concise","detailed"],"description":"concise는 주문번호·상태만"}}}}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 설명 | 도구를 쓸 때·방법을 모델에게 알리는 글 |
| [에이전트-컴퓨터 인터페이스(ACI)](#agent-computer-interface) | 도구 설계 전반(이름·입출력·오류) |
| [도구 평가·개선 루프](#tool-eval-loop) | 설명을 데이터로 고치는 절차 |
| [실수 방지형 도구 설계](#poka-yoke-tools) | 설명이 아니라 인자 구조로 오용을 차단 |
| [Tool Use](#tool-use) | 모델이 도구를 부르는 기본 메커니즘 |

## 더 읽을거리
- [Writing tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 도구 선택·네임스페이스·설명·토큰 효율·평가 방법(열어서 확인).
