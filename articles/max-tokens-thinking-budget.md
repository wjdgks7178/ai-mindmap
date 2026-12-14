# max_tokens와 생각 예산

> 현재 Claude 모델에서 **생각 토큰은 `max_tokens` 안에 포함**된다. 생각용 예산을 따로 정하지 않고, `max_tokens`(하드 상한)와 `effort`(소프트 지침) 두 가지로 비용을 묶는다.

## 쉽게 말하면
시험 시간 60분에 "생각"과 "답안 작성"이 모두 들어간다. 생각에 50분을 쓰면 답을 쓸 시간이 10분뿐이다. 총 시간(max_tokens)을 넉넉히 주고, 시간 배분은 "얼마나 꼼꼼히 할지"(effort)로 조절한다.

## 자세히
Anthropic API 문서(steering thinking, effort)를 확인했다.
- **별도 생각 토큰 예산을 설정하지 않는다**(적응형 생각). 비용 제어는 두 가지: ① `max_tokens`: 생각+답변을 합친 출력의 **하드 상한**. 도구 사용 루프에선 요청마다 각각 적용되어 턴 전체를 묶지 못한다. ② `effort`: 생각에 얼마나 배분할지의 **소프트 지침**. 토큰 수를 보장하지 않는다.
- 생각은 `max_tokens`를 소비한다(생각 내용이 반환되지 않아도). 생각 없이 답만 쓸 크기로 잡은 `max_tokens`는 어려운 문제에서 너무 작다. `stop_reason: "max_tokens"`가 보이면 선택지는 두 가지: **상한을 올리거나**(추론이 필요한 경우), **effort를 낮추거나**(과하게 생각한 경우).
- 권장: `xhigh`·`max`에서는 `max_tokens`를 크게(예: Opus 5에서 64k부터 조정). Sonnet 5.5의 에이전트 코딩은 모델 최대인 128,000을 쓰고 스트리밍.
- 과금: 생각 토큰은 출력 토큰으로 청구되며 `display: "omitted"`여도 같다. 실제 생각 토큰 수는 `usage.output_tokens_details.thinking_tokens`로 본다(예: output_tokens 348 중 thinking 312).
- 레거시: 일부 구형 모델은 `budget_tokens`로 생각 예산을 지정했다(Opus 4.5 문서 언급).

## 그림으로 보기
```mermaid
flowchart LR
  M["max_tokens = 하드 상한"] --> T["생각 토큰"]
  M --> R["답변 토큰"]
  E["effort = 배분 성향"] -.-> T
```
```mermaid
flowchart TD
  S["stop_reason = max_tokens"] --> Q{"잘린 답에 추론이 필요했나"}
  Q -->|"예"| U["max_tokens 상향"]
  Q -->|"아니오: 과한 생각"| D["effort 하향"]
```

## 예시
- 요청에 `max_tokens: 4096`, effort high로 어려운 코드 문제를 풀게 했더니 답이 중간에 잘림 → 16000으로 올린다.
- 사용량 로그에서 `thinking_tokens` 비중이 크면 단순 작업의 effort를 낮춘다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| max_tokens | 하드 상한 |
| effort | 소프트 지침 |
| budget_tokens | 구형 수동 생각 예산 |
| [작업 예산](#task-budgets) | 에이전트 루프 전체에 대한 권고 예산 |

## 더 읽을거리
- [Steering thinking (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 비용 제어·과금.
- [Effort (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/effort) — 모델별 max_tokens 권고.
