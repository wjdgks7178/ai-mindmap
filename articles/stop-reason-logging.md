# 종료 사유 기록

> 에이전트 실행이 왜 끝났는지(정상 완료, 횟수 한도, 예산 한도, 오류, 거절 등)를 구분해 기록하는 습관. 결과가 비어 있을 때 "실패"인지 "한도에 걸려 멈춘 것"인지 알려 준다.

## 쉽게 말하면
택배 조회에서 "배송 완료"와 "배송 불가"와 "분실"이 모두 "배송 종료"로만 나오면 다음 조치를 정할 수 없다. 에이전트도 어떤 이유로 멈췄는지를 남겨야 재개할지, 한도를 올릴지, 프롬프트를 고칠지 결정할 수 있다.

## 자세히
(Claude Agent SDK "How the agent loop works", 직접 확인 2026-12. SDK 버전에 따라 필드는 바뀔 수 있다.)
- **결과 메시지의 subtype**: 루프가 끝나면 `ResultMessage`가 오고 `subtype`이 종료 상태를 알려 주는 주된 방법이다.
  | subtype | 의미 | `result` 있음 |
  |---|---|---|
  | `success` | 정상 완료 | 예 |
  | `error_max_turns` | 최대 턴 한도 도달 | 아니오 |
  | `error_max_budget_usd` | 예산 한도 도달 | 아니오 |
  | `error_during_execution` | 실행 중 오류(예: 요청 취소) | 아니오 |
  | `error_max_structured_output_retries` | 구조화 출력 재시도 한도 내에 유효한 출력을 못 얻음 | 아니오 |
  `result` 필드는 `success`일 때만 있으므로 **subtype부터 확인하고 읽는다**.
- **모든 결과에 공통**: `total_cost_usd`, `usage`, `num_turns`, `session_id`. 오류 후에도 비용을 추적하고 세션을 재개할 수 있다. 서브에이전트 포함 전체 비용은 `modelUsage`(`model_usage`)로 본다.
- **`stop_reason`**: 마지막 응답에서 모델이 멈춘 이유(`end_turn` 정상, `max_tokens` 출력 토큰 한도, `refusal` 거절). 거절 감지는 `stop_reason == "refusal"`. 세션이 크래시한 뒤의 결과는 `error_during_execution`, 비용 필드가 0일 수 있고 `stop_reason`은 null.
- **오류 결과의 동작**: 단발 `query()`는 오류 결과를 낸 뒤 오류를 **일부러 던진다**(예: "Reached maximum number of turns"). 계속 진행하려면 try 블록으로 감싼다. 프로세스는 0이 아닌 코드로 종료한다.
- **기록 서식(이 지도의 제안)**: `{run_id, task, started_at, ended_at, subtype, stop_reason, num_turns, cost_usd, last_tool, last_error, session_id, 다음 조치}`. 한도에 걸렸다면 재개 가능한 `session_id`와 지금까지의 부분 결과를 함께 저장한다.
- **활용**: ① 종료 사유별 비율 대시보드(한도 도달이 늘면 작업이 어려워졌거나 프롬프트가 나빠진 것) ② `error_max_turns`는 한도 상향 또는 작업 분할, `error_max_budget_usd`는 예산 상향·모델 다운그레이드·[캐시/요약](#budget-guard), `refusal`은 프롬프트·정책 점검 ③ 조용한 실패 방지: 한도 사유는 알림.
- **주의**: 종료 사유 로그에 프롬프트·민감 정보를 그대로 넣지 않는다(개인정보 마스킹).

## 그림으로 보기
```mermaid
flowchart TD
  E["루프 종료"] --> R["ResultMessage.subtype 확인"]
  R -->|"success"| OK["결과 사용"]
  R -->|"error_max_turns"| T["한도 상향·작업 분할·재개"]
  R -->|"error_max_budget_usd"| B["예산·모델·프롬프트 조정"]
  R -->|"error_during_execution"| X["오류 조사·재시도 예산 확인"]
  R --> L["모든 경우 사유·비용·session_id 기록"]
```
```mermaid
flowchart LR
  A["사유 없이 '끝'"] --> A1["다음 조치 불명"]
  B["사유 기록"] --> B1["재개·조정·알림 자동화"]
```

## 예시
야간 정리 에이전트가 매일 40회 돌아 `success` 37, `error_max_turns` 2, `error_max_budget_usd` 1이었다. 한도 사유 3건은 아침 알림으로 올라가고, 기록된 `session_id`로 해당 작업만 한도를 올려 재개한다(가상 수치).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| subtype | 루프 종료 상태(성공·한도·오류) |
| stop_reason | 마지막 응답에서 모델이 멈춘 이유 |
| 로그 레벨 | 사건의 중요도, 종료 사유는 결과의 분류 |
| [예산 가드](#budget-guard)·[최대 반복](#max-iterations) | 멈추게 하는 장치, 이 노드는 멈춘 이유를 남김 |

## 더 읽을거리
- [How the agent loop works (Claude Agent SDK)](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 결과 subtype·stop_reason·한도 동작(직접 확인).
