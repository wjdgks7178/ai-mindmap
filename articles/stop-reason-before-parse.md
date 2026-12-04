# 파싱 전 stop_reason 확인

> 모델 응답에서 JSON 같은 구조화된 출력을 파싱하기 전에 먼저 `stop_reason`을 확인하는 습관. 출력 토큰 한도(`max_tokens`)에 걸려 잘린 응답이나 거절(`refusal`)을 정상 응답으로 오인해 파싱 오류·잘못된 처리를 하는 것을 막는다.

## 쉽게 말하면
택배 상자를 열기 전에 "배송 완료/파손/반송" 표시부터 보는 것이다. 반송 표시가 붙은 상자를 열어 내용물을 정상 주문으로 처리하면 사고가 난다. 응답이 정상 종료됐는지부터 확인하고 내용을 읽는다.

## 자세히
(출처: Claude Agent SDK 에이전트 루프 문서의 결과 처리 절을 열어 확인, 아래 JSON 시험은 이 세션에서 Python으로 직접 실행, 2026-12-04. `stop_reason` 값은 문서에 일부만 나열되어 있어 그 외 값은 확인하지 못했다.)
- **문서의 설명**: 결과에는 마지막 턴에서 모델이 왜 멈췄는지 알려 주는 `stop_reason` 필드가 있다. 흔한 값: `end_turn`(모델이 정상적으로 마침), `max_tokens`(출력 토큰 한도 도달), `refusal`(모델이 요청을 거절). 거절을 탐지하려면 `stop_reason == "refusal"`을 확인한다. 오류 결과의 `stop_reason`은 루프가 끝나기 전 마지막 어시스턴트 응답의 값을 가지며 세션 충돌 뒤 합성된 결과는 `null`이다.
- **왜 파싱 전인가(제안)**: `max_tokens`로 끊긴 JSON은 닫는 괄호가 없어 파싱이 실패하거나(운이 나쁘면) 일부만 읽혀 잘못된 값이 쓰인다. 거절 응답은 구조가 다르다.
- **직접 시험(Python `json`)**: 온전한 `{"name":"Kim","items":[1,2,3],"note":"hello"}`는 파싱되지만, 30자에서 잘린 문자열은 `JSONDecodeError`.
- **처리 규칙(제안)**: `end_turn`이면 파싱·검증, `max_tokens`면 한도를 늘리거나 이어 받기·분할 요청, `refusal`이면 사용자에게 설명하거나 요청을 수정, 알 수 없는 값은 안전하게 실패·기록.
- **구조화 출력과의 관계**: 스키마를 강제하는 기능(strict tool use 등)은 생성 형식을 맞추지만 응답이 잘렸는지는 별개로 확인해야 한다(제안; 문서에서 strict와 `stop_reason`의 상호작용을 직접 확인하지는 않았다, [strict tool use](#strict-tool-use-flag)).
- **AI 시사점**: 에이전트 코드에서 응답 텍스트를 바로 `json.loads`하는 패턴을 점검하고, 파싱 실패를 삼키지 않게 한다([도구 오류 메시지 설계](#tool-error-messages)).

## 그림으로 보기
```mermaid
flowchart TD
  R["모델 응답"] --> S{"stop_reason"}
  S -->|"end_turn"| P["파싱 + 검증"]
  S -->|"max_tokens"| T["잘림: 한도 증가 또는 이어 받기"]
  S -->|"refusal"| F["거절: 사용자에게 설명·요청 수정"]
  S -->|"그 외"| U["기록 후 안전하게 실패"]
```
```mermaid
flowchart LR
  A["온전한 JSON"] --> OK["json.loads 성공"]
  B["max_tokens로 잘린 JSON"] --> ER["JSONDecodeError"]
```

## 예시
```python
if result.stop_reason == "end_turn":
    data = json.loads(result.text)      # 파싱 + 스키마 검증
elif result.stop_reason == "max_tokens":
    raise RuntimeError("출력이 잘림: max_tokens를 늘리거나 분할 요청")
elif result.stop_reason == "refusal":
    handle_refusal(result)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| stop_reason | 모델이 멈춘 이유 |
| ResultMessage.subtype | SDK 루프가 끝난 이유(성공·한도 초과 등) |
| [strict tool use](#strict-tool-use-flag) | 생성 형식의 스키마 일치 |
| [max_turns 한도](#max-turns-limit) | 턴 수 한도 |

## 더 읽을거리
- [How the agent loop works (Agent SDK)](https://code.claude.com/docs/en/agent-sdk/agent-loop) — Handle the result, stop_reason(열어서 확인).
