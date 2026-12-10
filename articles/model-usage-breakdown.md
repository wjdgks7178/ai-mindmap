# modelUsage 모델별 집계

> Agent SDK 결과 메시지의 **`modelUsage`(Python은 `model_usage`)는 모델별 토큰과 비용 내역**이며 서브에이전트까지 포함한 전체 트리의 집계다.

## 쉽게 말하면
여러 부서(모델)가 쓴 비용을 부서별로 나눈 청구 명세서다. 팀 전체(서브에이전트 포함)가 한 장에 들어 있다.

## 자세히
(Agent SDK 비용 문서를 직접 읽었다.)
- 결과 메시지의 세 필드는 서브에이전트에 대해 다르게 센다: `usage`는 **제외**(최상위 루프만, 서브에이전트가 쓰면 과소 집계), `total_cost_usd`와 `modelUsage`는 **포함**. 전체 트리 집계에는 `modelUsage`를 쓰라고 문서가 권한다.
- 각 항목: `costUSD`, `inputTokens`, `outputTokens`, `cacheReadInputTokens`, `cacheCreationInputTokens`.
- `costBasis`: `list`(정가), `managed`(`modelPricing` 표), `unknown`(어느 표도 일치 안 함). Claude Code v2.1.246 이상.
- 예: 메인은 Opus, 서브에이전트는 Haiku처럼 여러 모델을 쓸 때 토큰이 어디로 가는지 본다.
```typescript
for (const [name, u] of Object.entries(message.modelUsage)) console.log(name, u.costUSD);
```

## 그림으로 보기
```mermaid
flowchart TD
  R["결과 메시지"] --> U["usage: 최상위 루프만"]
  R --> T["total_cost_usd: 서브에이전트 포함"]
  R --> M["modelUsage: 모델별, 서브에이전트 포함"]
```

## 예시
Opus 메인 + Haiku 서브에이전트 구성에서 모델별 비용 비중을 월간 리포트로 만든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| usage | 최상위 루프만 |
| modelUsage | 모델별·전체 트리 |

## 더 읽을거리
- [Agent SDK: Track cost and usage](https://code.claude.com/docs/en/agent-sdk/cost-tracking) — 직접 읽음.
