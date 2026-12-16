# thinking_tokens 사용량 읽기

> 응답의 `usage.output_tokens_details.thinking_tokens`는 **청구된 출력 토큰 중 내부 추론에 쓰인 양**을 알려 준다. 화면에 보이는 요약 길이와 다르다.

## 쉽게 말하면
식당 영수증에서 "요리 재료비"와 "접시에 올라온 양"이 다를 수 있다. 눈에 보이는 요리(요약)보다 주방에서 실제로 쓴 재료(사고 토큰)를 알려 주는 항목이 이 필드다.

## 자세히
(Claude 문서 "Steering thinking", "Extended thinking", 2026-12-16 확인.)
- 형태 예: `{"usage":{"input_tokens":25,"output_tokens":348,"output_tokens_details":{"thinking_tokens":312}}}`.
- `output_tokens`가 **청구 기준의 포괄적 총량**이고 `output_tokens_details`는 관찰용 읽기 전용 분해다. `thinking_tokens`는 항상 `output_tokens` 이하이며, 차이로 비추론 출력(답변 텍스트 등)을 어림할 수 있다.
- 값은 모델이 실제 생성한 **원본 추론량**이다. 요약된 텍스트의 길이가 아니다 → 보이는 토큰 수와 청구 토큰 수가 일치하지 않는다.
- 스트리밍에서는 이 분해가 **마지막 `message_delta` 이벤트**에만 나온다.
- 활용: 요청마다 `thinking_tokens / output_tokens` 비율을 로그로 남겨 effort 조정 효과를 본다([생각의 비용](#cost-latency-of-thinking)). 급증하면 effort를 낮추거나 프롬프트를 점검.

## 그림으로 보기
```mermaid
flowchart LR
  O["output_tokens 총 348"] --> T["thinking_tokens 312"]
  O --> A["그 외 답변 약 36"]
```

## 예시
```python
u = resp.usage
think = u.output_tokens_details.thinking_tokens
print(think, u.output_tokens - think)
```

## 헷갈리는 것과 비교
| 항목 | 의미 |
|---|---|
| output_tokens | 청구되는 전체 출력 |
| thinking_tokens | 그중 추론 |
| 요약 텍스트 길이 | 화면 표시용, 청구와 무관 |

## 더 읽을거리
- [Steering thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 과금과 usage 필드.
