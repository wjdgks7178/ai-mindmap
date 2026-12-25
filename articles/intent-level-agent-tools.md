# 의도 단위 에이전트 도구

> API 엔드포인트를 하나하나 도구로 노출하는 대신, 에이전트가 달성하려는 **일(의도)** 단위로 여러 호출을 묶은 도구를 주는 설계. REST 위에 동사형 도구를 한 겹 얹는 셈이다.

## 쉽게 말하면
식당에서 손님에게 "재료 창고 열쇠, 주방 열쇠, 계산대 열쇠"를 따로 주고 알아서 요리하라 하면 헤맨다. "오늘의 코스 주문하기" 버튼 하나를 주는 편이 낫다. 에이전트에게 자원 단위 API를 그대로 주면 호출 순서를 매번 추론해야 한다.

## 자세히
Anthropic 엔지니어링 글 "Writing tools for agents"(직접 읽음, 2026-12)의 원칙:
- **워크플로 통합**: `list_users`+`list_events`+`create_event` 대신 가용 시간을 찾아 예약까지 하는 `schedule_event` 하나. `read_logs`보다 일치하는 줄과 앞뒤 맥락만 돌려주는 `search_logs`. 겹치는 도구는 에이전트를 헷갈리게 한다.
- **이름 공간**: `asana_search`·`jira_search`처럼 서비스·자원 접두어로 구분(접두사/접미사 방식에 따라 성능이 달라지므로 시험).
- **의미 있는 응답**: `uuid`·`mime_type` 같은 저수준 값보다 `name` 같은 읽을 수 있는 필드. `response_format`(`concise`/`detailed`)로 선택하게 하면 간결 응답이 토큰을 약 1/3 쓴다고 보고.
- **토큰 효율**: 페이지네이션·필터·범위·잘라내기와 합리적 기본값. Claude Code는 도구 응답을 기본 25,000토큰으로 제한한다고 언급.
- **실행 가능한 오류**: 코드·트레이스백 대신 "입력을 이렇게 고쳐라"는 안내.
- **명확한 설명**: 새 팀원에게 설명하듯, 모호하지 않은 파라미터 이름(`user` 대신 `user_id`), 엄격한 스키마.
- **평가로 반복**: 실제 다단계 과제로 시험하고 대화 기록을 에이전트에게 검토시킨다.
- **주의(이 지도의 정리)**: 의도 단위로 묶을수록 한 호출의 부작용이 커진다. 쓰기 작업은 [재개 전 승인](#resume-approval-step) 같은 관문을 두고, 세밀한 제어가 필요하면 하위 도구도 남긴다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 자원단위["자원 단위 API"]
    U["list_users"] --> E["list_events"] --> C["create_event"]
  end
  subgraph 의도단위["의도 단위 도구"]
    S["schedule_event"]
  end
  AG["에이전트"] -->|"3번 호출·순서 추론"| 자원단위
  AG -->|"1번 호출"| 의도단위
```

## 예시
- 고객 지원: `get_customer`+`get_orders`+`get_tickets` 대신 `summarize_customer_issue(customer_id)`가 필요한 요약만 반환.
- 로그: `search_logs(query, context_lines=3, max_results=20)`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 의도 단위 도구 | 목적 달성 단위로 묶은 에이전트용 도구 |
| [RPC 스타일 vs REST](#rpc-style-vs-rest) | 사람 개발자용 API 주소 설계 |
| API 래퍼 도구 | 엔드포인트 1:1 노출. 호출 순서를 에이전트가 추론 |
| 워크플로 자동화 | 고정 순서로 실행. 의도 도구는 에이전트가 필요할 때 호출 |

## 더 읽을거리
- [Writing tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 도구 설계 원칙 전반(직접 읽음).
