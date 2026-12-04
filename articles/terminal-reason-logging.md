# 종료 사유 기록

> 에이전트 실행이 **왜 끝났는지**(성공·턴 한도·예산 한도·오류·거절)를 구분해 로그에 남기는 습관이다. "끝났다"는 사실만 남기면 정상 완료인지 도중에 잘린 것인지 알 수 없다.

## 쉽게 말하면
택배 조회에서 "배송 종료"만 보이면 받았는지 반송됐는지 모른다. "수령 완료", "주소 불명 반송"처럼 사유가 있어야 다음 조치를 정한다.

## 자세히
(출처: Claude Agent SDK 공식 문서 "How the agent loop works", 2026-12-04 열어 확인.)
- **루프 종료 신호(문서)**: 루프는 Claude가 도구 호출 없는 응답을 내면 끝나고, SDK는 `ResultMessage`를 낸다. 종료 상태의 주된 판별 필드는 `subtype`이다.
- **결과 subtype 표(문서)**:
  - `success`: 정상 완료(`result` 필드 있음)
  - `error_max_turns`: `maxTurns` 한도 도달
  - `error_max_budget_usd`: `maxBudgetUsd` 한도 도달
  - `error_during_execution`: 요청 취소 등 오류로 중단
  - `error_max_structured_output_retries`: 유효한 구조화 출력을 재시도 한도 안에 못 만듦
  `success`가 아니면 `result`가 없으므로 먼저 subtype을 검사한다.
- **모든 결과에 공통(문서)**: `total_cost_usd`, `usage`, `num_turns`, `session_id`가 들어 있어 오류 뒤에도 비용을 추적하고 재개할 수 있다.
- **`stop_reason`(문서)**: 마지막 응답에서 모델이 멈춘 이유. `end_turn`, `max_tokens`, `refusal` 등이 있고 거절은 `stop_reason == "refusal"`로 감지한다. 세션 충돌 뒤 합성된 결과는 `null`이다.
- **한도 도달 처리(문서 예)**: `error_max_turns`면 세션 ID로 더 큰 한도로 재개, `error_max_budget_usd`면 예산 소진을 알린다. 단발 `query()`는 오류 결과 뒤 예외를 던지므로 try로 감싼다.
- **로그에 남길 항목(해석)**: subtype, stop_reason, num_turns, total_cost_usd, session_id, 마지막 도구 호출, 사람이 이어받을 때 필요한 상태.

## 그림으로 보기
```mermaid
flowchart TD
  R["ResultMessage"] --> S{"subtype"}
  S -->|"success"| A["결과 사용"]
  S -->|"error_max_turns"| B["더 큰 한도로 재개"]
  S -->|"error_max_budget_usd"| C["예산 소진 보고"]
  S -->|"error_during_execution"| D["오류 조사·재시도"]
```
```mermaid
flowchart LR
  L["종료 로그"] --> L1["subtype"] --> L2["stop_reason"] --> L3["턴 수·비용"] --> L4["session_id"]
```

## 예시
```python
if isinstance(message, ResultMessage):
    log.info("end", subtype=message.subtype, turns=message.num_turns,
             cost=message.total_cost_usd, session=message.session_id)
```
- 야간 자동화: 아침에 로그에서 `error_max_turns`가 보이면 "미완성"이라고 판단하고 이어서 재개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 종료 사유 | 왜 끝났는지(subtype) |
| `stop_reason` | 마지막 응답에서 모델이 멈춘 이유 |
| [에이전트 종료 조건](#loop-termination) | 언제 멈출지 설계 |
| [포기하고 보고하기](#give-up-and-report) | 막힐 때의 종료 방식 |

## 더 읽을거리
- [How the agent loop works (Agent SDK)](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 결과 subtype 표와 `stop_reason`(열어 확인).
