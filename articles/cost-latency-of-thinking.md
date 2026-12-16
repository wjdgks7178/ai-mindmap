# 생각의 비용과 지연

> 추론 모델이 답 전에 쓰는 **사고 토큰은 출력 토큰으로 과금**되고 생성 시간도 걸린다. 많이 생각할수록 정확도는 오를 수 있지만 비용·지연이 커진다.

## 쉽게 말하면
택시 미터기는 달리는 동안 계속 올라간다. "한 번 더 확인해 볼게요" 하며 빙빙 돌수록 요금이 올라가듯, 모델이 오래 고민할수록 요금과 대기 시간이 늘어난다. 쉬운 길에서는 고민을 줄여야 한다.

## 자세히
(Claude 문서 "Steering thinking", 2026-12-16 확인.)
- 과금: 사고에 쓴 토큰은 **출력 토큰**으로 청구된다. 이전 턴의 사고 블록이 컨텍스트에 남으면 **입력 토큰**으로도 청구된다(모델별 보존 기본값 다름).
- **보이는 양과 청구되는 양은 다르다**: `display`가 요약본이든 생략이든 청구는 모델이 실제 생성한 전체 사고 토큰 기준이다. `usage.output_tokens_details.thinking_tokens`로 확인한다(`output_tokens`의 일부).
- 비용 통제 2가지: `max_tokens`(사고+답변 합계 하드 상한)와 `effort`(사고량에 대한 부드러운 지침). 사고가 `max_tokens`를 다 쓰면 답이 잘리므로 `stop_reason: "max_tokens"`가 보이면 상한을 올리거나 effort를 낮춘다.
- effort 수준: `max > xhigh > high(대부분 모델 기본) > medium(Opus 5.5·Haiku 5.5 기본) > low`. low는 단순 작업에서 사고를 건너뛴다. 도구 루프에서는 첫 요청에 사고가 몰리고 이후 요청은 건너뛸 수 있다.
- 사고를 줄이려면 프롬프트 지시보다 **effort를 낮추는 것**이 먼저다(문서: Sonnet 5.5·Haiku 5.5·Fable 5.2에서 "생각하지 마"라는 지시는 안정적으로 듣지 않았다고 Anthropic이 밝힘).
- effort를 요청 중간에 바꾸면 프롬프트 캐시가 깨질 수 있다. 대화마다 값을 고정한다.
- 지연: 사고 토큰도 한 개씩 생성되므로 [E2E 지연](#e2e-latency-formula)에 TPOT × 사고 토큰 수만큼 더해진다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["요청"] --> T["사고 토큰 생성<br/>비용·시간"]
  T --> A["답변 토큰"]
  T --> B["청구: 출력 토큰으로 합산"]
  E["effort·max_tokens"] -. 조절 .-> T
```

## 예시
- 분류 같은 단순 작업: effort를 `low`로 → 사고 거의 없이 빠르고 저렴.
- 복잡한 디버깅: `high` 이상 + `max_tokens`를 넉넉히(예: 16000).
- 비용 모니터링: 응답의 `thinking_tokens` 비율을 로그로 남겨 급증을 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 보이는 요약 | 사고의 일부; 청구는 전체 |
| max_tokens | 하드 상한 |
| effort | 사고량 선호도(보장 아님) |
| [생각 예산](#thinking-budget-setting) | 구 방식; 신 방식은 effort |

## 더 읽을거리
- [Steering thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — effort 수준·과금·캐시.
