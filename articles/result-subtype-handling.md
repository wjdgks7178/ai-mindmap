# 결과 subtype 처리

> 에이전트 실행이 끝나면 결과 메시지의 `subtype`으로 "성공했나, 한도에 걸렸나, 오류였나"를 구분하고 각각 다르게 분기하는 코드 패턴. 한도 도달을 일반 오류와 같이 취급하지 않는 것이 핵심이다.

## 쉽게 말하면
택배 조회 화면의 "배송 완료 / 주소 불명 / 분실"처럼 결과 상태를 구분해야 후속 조치가 달라진다. 모두 "실패"로만 처리하면 "시간 초과로 멈춘 것"을 "고장"으로 오해해 처음부터 다시 돌린다.

## 자세히
(Claude Agent SDK "How the agent loop works" 문서의 Handle the result 절 직접 확인 2026-12.)
- **subtype 표(문서)**:
  | subtype | 의미 | `result` 필드 |
  |---|---|---|
  | `success` | 정상 완료 | 있음 |
  | `error_max_turns` | `maxTurns` 한도에 걸려 미완 | 없음 |
  | `error_max_budget_usd` | `maxBudgetUsd` 한도에 걸려 미완 | 없음 |
  | `error_during_execution` | 실행 중 오류(예: 요청 취소) | 없음 |
  | `error_max_structured_output_retries` | 재시도 한도 안에서 유효한 구조화 출력을 못 냄 | 없음 |
  `result` 필드는 `success`에만 있으니 읽기 전에 **반드시 subtype부터 확인**한다.
- **공통으로 읽을 수 있는 것**: 모든 subtype의 결과가 `total_cost_usd`, `usage`, `num_turns`, `session_id`를 담아 오류 뒤에도 비용을 추적하고 세션을 재개할 수 있다. 파이썬에서는 일부 필드가 Optional이라 `None` 검사가 필요하다. 세션 충돌 후 결과는 비용 필드가 0일 수 있다.
- **예외 동작(문서)**: 단발 `query()`는 오류 결과 메시지를 내보낸 뒤 **예외를 던진다**(예: "Reached maximum number of turns"). 이는 의도된 동작이라 루프를 try로 감싸 계속 진행한다. 스트리밍 입력 세션은 충돌이 아니면 살아 있어 계속 메시지를 보낼 수 있다.
- **`stop_reason`**: 모델이 마지막 턴을 멈춘 이유(`end_turn`, `max_tokens`, `refusal` 등). 거절은 `stop_reason == "refusal"`로 감지한다. 오류 결과에서도 마지막 응답의 값이 담긴다.
- **분기 패턴(문서 예의 변형)**:
  ```python
  if isinstance(message, ResultMessage):
      session_id = message.session_id
      if message.subtype == "success":
          use(message.result)
      elif message.subtype == "error_max_turns":
          offer_resume(session_id)        # 한도를 올려 재개할지 묻기
      elif message.subtype == "error_max_budget_usd":
          report_partial_and_ask(session_id)
      else:
          alert_and_log(message.subtype)  # 실행 오류
  ```
- **설계 원칙(이 지도의 제안)**: ① 한도형(`error_max_*`)은 "재개 가능한 중단"으로, 실행 오류는 "조사 필요"로 분리 ② 모든 subtype을 로그에 남긴다([중단 사유 로깅](#stop-reason-logging)) ③ 부분 결과는 [상한 도달 시 저장](#partial-result-on-limit) 방식으로 ④ 한도형이 반복되면 한도를 올리기 전에 원인을 본다.

## 그림으로 보기
```mermaid
flowchart LR
  R["ResultMessage"] --> S{"subtype"}
  S -->|success| OK["result 사용"]
  S -->|"error_max_turns / budget"| L["부분 결과 + 재개 제안"]
  S -->|"error_during_execution"| E["오류 알림·조사"]
```
```mermaid
flowchart TD
  A["단발 query"] --> B["오류 결과 메시지 전달"]
  B --> C["예외 발생"]
  C --> D["try로 감싸 계속 처리"]
```

## 예시
야간 배치가 `error_max_turns`로 끝난 작업 5건을 "미완료, 재개 가능"으로 따로 기록해 아침에 한도를 늘려 재개하고, `error_during_execution` 1건은 로그와 함께 담당자에게 알림을 보냈다(가상 운영).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| subtype | 종료 상태를 구분하는 필드 |
| `stop_reason` | 모델이 마지막 응답을 멈춘 이유 |
| 예외(exception) | 단발 호출이 오류 결과 뒤 던지는 실행 흐름 신호 |
| [한도 후 재개](#resume-after-limit) | 한도형 결과 뒤 세션을 이어 가는 처리 |

## 더 읽을거리
- [How the agent loop works (Claude Agent SDK)](https://code.claude.com/docs/en/agent-sdk/agent-loop) — Handle the result 절과 subtype 표(직접 확인, 1차 출처).
