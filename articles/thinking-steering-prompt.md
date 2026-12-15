# 프롬프트로 생각량 유도

> 프롬프트로 생각량 유도는 effort 레벨을 바꾸지 않고 **시스템 프롬프트나 사용자 메시지의 문구로 AI가 얼마나 자주·깊게 생각할지** 조절하는 방법이다. effort보다 문구에 민감하고 일부 모델에선 잘 먹히지 않는다.

## 쉽게 말하면
직원에게 "이건 신중히 검토하세요"라고 말하면 더 오래 생각하고, "그냥 바로 답하세요"라고 하면 빨리 답한다. 하지만 어떤 직원은 지시를 무시하고 습관대로 일한다. 그런 직원에게는 업무 강도(effort)를 직접 조정하는 편이 확실하다.

## 자세히
Anthropic의 「Steering thinking」 문서를 직접 열어 확인했다(2026-12-15).
- **순서**: ① 업무의 품질·지연 균형에 맞는 effort를 먼저 정하고 ② 그 레벨에서도 생각 빈도가 안 맞을 때만 프롬프트 지침을 더한다. 생각을 줄이고 싶다면 프롬프트보다 **effort를 낮추는 것이 먼저**다.
- **시스템 프롬프트 예(생각 줄이기)**: "Extended thinking adds latency and should only be used when it will meaningfully improve answer quality, typically for problems that require multistep reasoning. When in doubt, respond directly."
- **생각 늘리기**: "This task involves multistep reasoning. Think carefully before responding."
- **메시지별 유도**: 사용자 메시지 끝에 "Please think hard before responding."(생각 유도)나 "Answer directly without deliberating."(생각 억제)를 붙인다. 에이전트 하네스가 계획 단계에서는 앞 문구를, 단순 확인 단계에서는 뒤 문구를 붙이는 식이다.
- **한계(문서 명시)**: Sonnet 5.5는 시스템 프롬프트로 "생각을 줄여라"가 안정적으로 먹히지 않고, Haiku 5.5는 "바로 답하라"고 해도 생각을 멈추지 않으며, Fable 5.2는 `medium` 이상에서 "숙고하지 말고 바로 답하라"는 지시로도 생각을 멈추지 않았다고 Anthropic의 시험을 인용한다. 이런 경우 effort를 낮추거나 **메시지별 effort**(베타)를 쓴다 — 캐시도 유지된다.
- **효과는 문구에 민감**: 한 문구가 안 먹히면 더 직접적인 변형을 시도하라고 한다.
- **검증 의무**: 대표 트래픽을 지침 있음·없음으로 돌려 thinking 블록 유무, 출력 토큰, 지연, 품질을 비교하고 배포한다. 생각을 덜 시키면 추론이 필요한 작업의 품질이 떨어질 수 있다.
- 참고: 생각이 매 요청마다 반드시 일어나는 것은 아니다. 레벨이 `max`여도 도구 결과만 처리하는 후속 요청에서는 생략될 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  A["생각이 너무 많음/적음"] --> B["1. effort 조정"]
  B --> C{"해결?"}
  C -->|"아니오"| D["2. 시스템 프롬프트 지침"]
  D --> E{"해결?"}
  E -->|"아니오"| F["3. 메시지별 문구 또는 메시지별 effort"]
  C -->|"예"| G["측정 후 배포"]
  E -->|"예"| G
```
```mermaid
flowchart TD
  P["프롬프트 유도"] --> P1["문구에 민감"]
  P --> P2["모델에 따라 무효"]
  P --> P3["반드시 측정"]
```

## 예시
```
[system] 확장 생각은 지연을 늘립니다. 다단계 추론이 필요한 문제에만 사용하세요.
         확신이 없으면 바로 답하세요.
[user]   (계획 수립 단계) ... Please think hard before responding.
[user]   (단순 확인 단계) ... Answer directly without deliberating.
```
- 고객 응대 봇에서 FAQ 응답은 effort를 낮추고, 환불 정책 해석처럼 어려운 질문만 "think carefully" 문구를 붙여 비교 실험한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| effort | 보정된 제어, 우선 사용 |
| 프롬프트 유도 | 문구 기반, 모델·문구에 따라 효과 변동 |
| 메시지별 effort | 턴마다 레벨 변경, 캐시 유지(베타) |
| [thinking 끄기](#thinking-disabled-modes) | 모델별로 허용 여부·조건이 다름 |

## 더 읽을거리
- [Steering thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 문구 예와 한계.
- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) — 우선 사용할 제어.
