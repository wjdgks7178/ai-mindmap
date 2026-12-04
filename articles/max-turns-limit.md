# max_turns 한도

> 에이전트 루프가 최대 몇 번의 "턴"까지 돌지 정해, 끝없이 도는 폭주를 끊는 옵션. Claude Agent SDK에서는 `max_turns`(TypeScript는 `maxTurns`)다.

## 쉽게 말하면
등산 안내인이 "오늘 걸음은 최대 3만 보까지만"이라고 한도를 정해 두는 것이다. 목표 지점에 못 닿아도 한도에 닿으면 멈추고 "여기까지 왔다"를 보고한다. 그래야 길을 잃고 하염없이 걷는 일이 없다.

## 자세히
(출처: Claude Agent SDK 문서 "How the agent loop works", Python 레퍼런스를 열어 확인, 2026-12-04. 옵션 이름·버전 요건은 바뀔 수 있다.)
- **턴의 정의**: 루프를 한 번 도는 것 — Claude가 출력하고 도구 호출이 있으면 SDK가 실행해 결과를 다시 Claude에게 준다. 도구 호출이 없는 출력이 나오면 루프가 끝난다.
- **세는 법**: 도구 호출이 있는 턴 하나하나에 최종 텍스트 응답 1턴을 더한다. 문서 예시("auth.ts 테스트 고쳐 줘")는 도구 턴 3 + 최종 1 = 4턴. `max_turns=2`면 수정 단계 전에 멈춘다. 마지막 응답 턴이 모자라면 최종 응답 없이 `error_max_turns`로 끝난다.
- **기본값**: 제한 없음(`None`). 잘 정의된 작업엔 괜찮지만 "코드베이스를 개선해"처럼 열린 요청은 오래 돌 수 있어, 운영 에이전트에는 한도 설정을 좋은 기본값으로 권한다.
- **초과 시**: 마지막 `ResultMessage`의 `subtype`이 `error_max_turns`, `is_error=True`, `result`는 없음. 결과에는 `total_cost_usd`, `usage`, `num_turns`, `session_id`가 있어 비용 추적과 **세션 재개**가 가능하다. 단발 `query()`는 오류 결과를 낸 뒤 예외를 던지므로 try로 감싼다.
- **짝꿍**: `max_budget_usd`(예상 비용 상한, 초과 오차가 있어 여유를 둠). 서브에이전트 비용도 합산된다. 자세한 건 [예산 한도](#budget-limits).
- **주의(내 의견)**: 한도에 닿으면 작업이 중간에서 끊기므로 [마무리 모드](#graceful-wrap-up)와 진행 기록 저장을 함께 설계한다.

## 그림으로 보기
```mermaid
flowchart TD
  S["프롬프트"] --> T["턴: 모델 출력"]
  T --> C{"도구 호출?"}
  C -->|"예"| X["도구 실행"]
  X --> N{"턴 수 ≥ max_turns?"}
  N -->|"아니오"| T
  N -->|"예"| E["error_max_turns 종료"]
  C -->|"아니오"| F["success 종료"]
```
```mermaid
flowchart LR
  A["error_max_turns"] --> B["session_id 저장"]
  B --> C["더 큰 한도로 세션 재개"]
```

## 예시
```python
options = ClaudeAgentOptions(max_turns=30, max_budget_usd=0.50)
async for m in query(prompt="인증 모듈 테스트 실패 원인을 찾아 고쳐", options=options):
    if isinstance(m, ResultMessage) and m.subtype == "error_max_turns":
        print("턴 한도 도달, 세션 재개 가능:", m.session_id)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| max_turns | 루프 횟수로 끊음 |
| [예산 한도](#budget-limits) | 비용·토큰으로 끊음 |
| [마무리 모드](#graceful-wrap-up) | 한도 근처에서 정리하고 멈추는 행동 |
| [에이전트 루프](#agent-loop) | 턴이 반복되는 기본 구조 |

## 더 읽을거리
- [How the agent loop works (Claude Agent SDK)](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 턴 정의, 한도, 결과 서브타입(열어서 확인).
- [Agent SDK Python 레퍼런스](https://code.claude.com/docs/en/agent-sdk/python) — max_turns·max_budget_usd 옵션(열어서 확인).
