# 토큰·비용 예산 한도

> 에이전트 루프는 스스로 멈추지 않으면 끝없이 돈다. **턴 수·비용·시간의 상한**을 걸어 폭주와 요금 사고를 막는 정지 조건이다.

## 쉽게 말하면
택시에 "미터기 5만 원 넘으면 세워 주세요"라고 미리 말해 두는 것이다. 목적지에 못 갔더라도 거기서 멈추고, 승객(사람)이 다시 판단한다.

## 자세히
(출처: Claude Agent SDK Python 문서를 열어 확인, 2026-12-03. 필드·기본값은 버전에 따라 바뀔 수 있다.)
- **`max_turns`**(기본 None): 에이전트 턴이 이 수에 닿으면 실행이 멈춘다.
- **`max_budget_usd`**(기본 None): 클라이언트 쪽 비용 추정치가 이 값에 닿으면 멈춘다. **추정이라 약간 넘을 수 있어 여유를 둔다.** 이어받은(resume) 세션의 누적 비용은 세지 않고 이번 호출 지출만 센다.
- **`permission_mode`**: 도구 승인 방식이지 길이 제한이 아니다. 무인 실행엔 `"dontAsk"`(승인이 필요한 호출은 거부) 같은 값을 쓴다.
- **결과로 확인**: `ResultMessage.subtype`이 `"success"`, `"error_max_turns"`, `"error_max_budget_usd"` 등. 어떤 한도에 걸렸는지는 `is_error`가 아니라 **`subtype`** 으로 본다. `num_turns`, `total_cost_usd`(추정), `terminal_reason`(예 `"completed"`, `"max_turns"`), `errors`, 서브에이전트까지 포함한 `model_usage`(비용 집계는 이걸 권장).
- **설계 요령**: 한도 도달은 오류가 아니라 **정상적인 종료 경로**로 취급 — 진행 상황을 저장하고 사람에게 알린다([체크포인트](#checkpointer)). 한도는 층층이: 호출당 턴·비용, 일일 총액, 사용자당 쿼터. 한도 근처에선 "마무리 모드"(남은 일을 목록으로 정리)로 전환하는 규칙도 유용하다.
- **현실 사례**: 이 지식 지도를 만드는 루틴도 "사용량 한도 또는 50분"이라는 두 가지 정지 조건으로 돈다(시간 한도 + 사용량 한도).

## 그림으로 보기
```mermaid
flowchart TD
  L["에이전트 루프"] --> C{"한도 확인"}
  C -->|"턴 < max_turns<br/>비용 < max_budget_usd"| L
  C -->|"도달"| S["저장 + 중단"]
  S --> H["사람에게 보고"]
```
```mermaid
flowchart LR
  R["ResultMessage"] --> A["success"]
  R --> B["error_max_turns"]
  R --> D["error_max_budget_usd"]
```

## 예시
```python
options = ClaudeAgentOptions(max_turns=10, max_budget_usd=0.50, permission_mode="dontAsk")
# 결과 subtype이 "error_max_budget_usd"면 진행 상황을 저장하고 알림
```
교육 활동: 같은 과제를 max_turns 3과 30으로 돌려 결과 품질과 비용을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 예산 한도 | 비용·턴이 닿으면 강제 종료 |
| 컨텍스트 윈도우 | 한 번에 볼 수 있는 입력 길이 |
| 속도 제한(rate limit) | 단위 시간당 호출량 제한(서비스 측) |
| [정지 조건](#stop-conditions) | 한도는 그 중 하나(완료·실패·사람 개입도 있음) |
| [노력 규모 규칙](#effort-scaling-rule) | 과제 난이도에 맞춰 자원을 배분 |

## 더 읽을거리
- [Agent SDK Python 레퍼런스](https://code.claude.com/docs/en/agent-sdk/python) — 한도 옵션과 결과 필드(열어서 확인).
