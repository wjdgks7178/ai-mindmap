# 도구 통합

> API 엔드포인트마다 도구를 만들지 않고, 여러 저수준 호출을 하나의 업무 단위 도구로 묶어 에이전트의 호출 횟수·컨텍스트 낭비·오선택을 줄이는 설계.

## 쉽게 말하면
식당에서 "재료 목록 보기 → 재료 고르기 → 불 켜기 → 조리"를 손님이 일일이 시키면 번거롭다. "된장찌개 하나"라는 메뉴(업무 단위)가 있으면 한 번에 끝난다. 에이전트용 도구도 API 조각이 아니라 메뉴(업무) 단위로 만든다.

## 자세히
(출처: Anthropic Engineering "Writing tools for agents"를 열어 확인, 2026-12-04.)
- **흔한 실수**: 기존 소프트웨어 기능·API 엔드포인트를 그대로 감싸 도구로 만드는 것. 사람 프로그램과 달리 에이전트는 컨텍스트가 한정되어 있다.
- **글의 통합 예시 3가지**
  - `list_users` + `list_events` + `create_event` → `schedule_event`(가용 시간 찾고 예약까지)
  - `read_logs` → `search_logs`(관련 줄과 앞뒤 맥락만)
  - `get_customer_by_id` + `list_transactions` + `list_notes` → `get_customer_context`(최근·관련 정보 한 번에)
- **왜 통합하나**: 도구와 설명 하나하나가 컨텍스트를 차지하고, 기능이 겹치면 고르기 어려워진다("너무 많거나 겹치는 도구는 효율적 전략을 방해").
- **비유(글)**: 주소록을 처음부터 끝까지 읽지 말고 알파벳으로 해당 쪽에 바로 가듯, `list_contacts`보다 `search_contacts`.
- **주의(내 의견)**: 지나친 통합은 한 도구의 인자·분기가 복잡해져 오히려 오용을 부른다. 평가로 균형을 잡는다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 통합 전
    A1["list_users"] --> A2["list_events"] --> A3["create_event"]
  end
  subgraph 통합 후
    B["schedule_event"]
  end
  A3 -.->|"3호출 → 1호출"| B
```
```mermaid
flowchart TD
  API["API 엔드포인트 N개"] --> W{"어떻게 노출?"}
  W -->|"1:1 래핑"| X["도구 폭증·겹침·오선택"]
  W -->|"업무 흐름 단위"| Y["소수의 고영향 도구"]
```

## 예시
고객지원 에이전트: `get_customer_by_id`, `list_transactions`, `list_notes`를 따로 두면 매 문의마다 3번 호출·긴 응답. `get_customer_context(customer_email)`가 최근 주문 3건·미해결 티켓·메모 요약만 돌려주면 1번에 끝난다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 통합 | 여러 호출을 업무 단위 하나로 |
| [도구 이름 공간](#tool-namespacing) | 도구를 늘린 채 이름으로 구분 |
| [응답 상세도 선택](#response-format-enum) | 한 도구의 응답 크기 조절 |
| [에이전트-컴퓨터 인터페이스(ACI)](#agent-computer-interface) | 도구 설계 전반 |

## 더 읽을거리
- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — "Choosing the right tools for agents" 절(열어서 확인).
