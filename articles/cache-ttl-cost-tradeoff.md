# 캐시 TTL과 비용 맞교환

> Agent SDK는 프롬프트 캐싱을 자동 사용하며, **캐시 TTL을 1시간으로 늘리면 쓰기 비용은 오르지만 읽기 적중이 늘어** 짧은 세션이 많은 워크로드에 이득일 수 있다.

## 쉽게 말하면
냉장 보관 기한을 늘리면(1시간) 보관료는 더 들지만 음식을 버리는 일(캐시 만료)이 줄어든다.

## 자세히
(Agent SDK 문서와 Claude 프롬프트 캐싱 문서를 직접 읽었다.)
- 자동 캐싱: 별도 설정 없이 사용. `cache_creation_input_tokens`(쓰기, 표준 입력보다 높은 요율)와 `cache_read_input_tokens`(읽기, 할인 요율)를 `input_tokens`와 따로 추적해 절감 효과를 본다.
- API 키나 Bedrock·Vertex·Foundry에서는 기본 **5분 TTL**. 같은 시스템 프롬프트로 5분보다 긴 간격의 짧은 세션이 많으면 세션마다 정가를 낸다.
- `ENABLE_PROMPT_CACHING_1H` 환경 변수로 1시간 TTL을 요청한다(쓰기는 5분 쓰기보다 비싸다 — 모델 문서 기준 5분 1.25배, 1시간 2배).
- 더 세밀하게: `CLAUDE_CODE_PROMPT_CACHE_TTL`(메인 대화), `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`(그 외), 각각 `5m`/`1h`.
- 구독 요금제는 포함 사용량 안에서 메인 턴이 1시간 TTL을 받는다(문서 설명).

## 그림으로 보기
```mermaid
flowchart LR
  A["세션 간격 5분 초과 + 같은 프롬프트"] --> B["5분 TTL: 매번 쓰기"]
  A --> C["1시간 TTL: 쓰기 비용↑, 읽기 적중↑"]
```

## 예시
고객 상담 에이전트가 시간당 여러 번 시작되며 같은 긴 시스템 프롬프트를 쓴다면 1시간 TTL을 시험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 5분 TTL | 쓰기 저렴, 만료 빠름 |
| 1시간 TTL | 쓰기 비쌈, 재사용 많음 |

## 더 읽을거리
- [Agent SDK: Track cost and usage](https://code.claude.com/docs/en/agent-sdk/cost-tracking) — 직접 읽음.
