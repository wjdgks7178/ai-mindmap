# 도구 통합과 네임스페이스

> 에이전트가 자주 이어서 하는 여러 단계를 **하나의 도구로 묶고**, 도구가 많아지면 **접두어로 이름을 구분**해 선택 혼란을 줄이는 설계.

## 쉽게 말하면
비서에게 "일정 잡아 줘"를 시킬 때 사용자 목록 조회 → 빈 시간 조회 → 일정 생성을 따로 시키면 매번 헤맨다. "일정 잡기" 도구 하나가 이 세 단계를 안에서 처리해 주면 훨씬 단순하다.

## 자세히
(Anthropic Engineering, *Writing effective tools for agents*, 2025-09-11 — 직접 읽음)
- **다단계 워크플로를 한 도구로**
  | 쪼개진 도구 | 통합 도구 |
  |---|---|
  | `list_users` + `list_events` + `create_event` | `schedule_event`(가용 시간 찾고 예약까지) |
  | `read_logs` | `search_logs`(관련 줄과 주변 맥락만) |
  | `get_customer_by_id` + `list_transactions` + `list_notes` | `get_customer_context` |
- **원칙**: 평가 과제와 맞는 **고영향 워크플로 몇 개**에 맞춘 도구부터 만들고 늘린다. **서로 겹치는 도구는 에이전트를 산만하게** 한다.
- **네임스페이스**: 서비스·리소스별 공통 접두어(`asana_search`, `jira_search`, `asana_projects_search`, `asana_users_search`). 접두어 방식과 접미어 방식이 평가 결과에 **의미 있는 영향**을 주며 모델마다 다르므로 자기 평가로 고른다.
- **`action` 파라미터 방식(해석)**: 한 도구에 `action` 인자로 여러 동작을 넣어 도구 수를 줄일 수 있지만, 스키마가 복잡해져 오히려 잘못 호출될 수 있다. 어느 쪽이 나은지 평가한다.
- **트레이드오프**: 통합 도구는 호출 수와 컨텍스트 소비를 줄이지만 내부 로직이 커지고 유연성이 떨어진다. 도구가 너무 많을 때는 필요한 것만 불러오는 설계도 있다 → [점진적 도구 탐색](#progressive-tool-discovery).

## 그림으로 보기
```mermaid
flowchart LR
    A["list_users"] --> X["에이전트가 3번 호출"]
    B["list_events"] --> X
    C["create_event"] --> X
    X --> S["schedule_event 1번 호출"]
```
```mermaid
flowchart TD
    N["도구 이름 체계"] --> P1["asana_search"]
    N --> P2["asana_projects_search"]
    N --> P3["jira_search"]
    P1 --> Q["서비스별로 구분되어 선택 쉬움"]
```

## 예시
- 고객 지원 에이전트: 고객 정보·거래·메모 조회 3개 도구를 `get_customer_context` 하나로 합쳐 호출 횟수와 실수가 줄어드는지 평가.
- 교육 포인트: "도구가 많을수록 똑똑하다"가 아니라 "도구가 겹치면 헷갈린다".

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 통합 | 단계를 묶어 호출 수 감소 |
| 네임스페이스 | 이름 접두어로 구분 |
| [도구 노출 최소화](#tool-selection) | 현재 필요한 도구만 노출 |
| [MCP](#mcp) | 도구를 표준 방식으로 연결하는 프로토콜 |

## 더 읽을거리
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 통합·네임스페이스(직접 읽음).
