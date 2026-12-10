# subtype별 알림 정책

> 결과 메시지의 **`subtype`(success, error_max_turns, error_max_budget_usd, error_during_execution 등)에 따라 다른 알림과 대응**을 연결한다.

## 쉽게 말하면
병원에서 "정상 퇴원", "병상 부족 전원", "응급 사고"를 같은 방식으로 처리하지 않는 것과 같다.

## 자세히
(Agent SDK 에이전트 루프 문서 직접 확인.)
| subtype | 의미 | `result` 필드 |
|---|---|---|
| `success` | 정상 완료 | 있음 |
| `error_max_turns` | `maxTurns` 한도 | 없음 |
| `error_max_budget_usd` | 예산 한도 | 없음 |
| `error_during_execution` | 실행 중 오류(예: 요청 취소) | 없음 |
| `error_max_structured_output_retries` | 구조화 출력 재시도 한도 내 유효 출력 없음 | 없음 |
- `result`는 `success`에만 있으니 항상 subtype부터 확인한다.
- 세션 충돌 후의 `error_during_execution`은 비용 필드가 0으로 채워질 수 있고 `stop_reason`이 `null`이다.
- 일반 대응(이 지도의 정리): max_turns → 작업 쪼개기·한도 상향 후 resume, max_budget → 예산 검토·모델 낮추기, during_execution → 로그 점검, structured_output → 스키마·프롬프트 점검.

## 그림으로 보기
```mermaid
flowchart TD
  R["ResultMessage"] --> S{"subtype"}
  S -->|success| OK["결과 사용"]
  S -->|error_max_turns| T["턴 한도 알림"]
  S -->|error_max_budget_usd| B["예산 알림"]
  S -->|error_during_execution| E["오류 조사"]
```

## 예시
예산 한도 도달은 재무 채널, 실행 중 오류는 개발 채널로 알림.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| success | 결과 사용 |
| error_* | 원인별 후속 조치 |

## 더 읽을거리
- [Agent SDK: How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 직접 읽음.
