# 토큰 사용량 로깅

> 모든 API 호출의 **토큰 사용량을 칸별로 기록**해 어디서 비용이 새는지 찾는 습관. 입력·출력·캐시·생각 토큰을 나눠 적어야 낭비가 보인다.

## 쉽게 말하면
가계부에 "식비"라고만 적으면 어디서 새는지 모른다. "외식·장보기·배달"로 나눠 적어야 줄일 곳이 보인다. 토큰도 칸별로 적는다.

## 자세히
- **기록할 칸(근거는 공식 문서)**
  | 칸 | 출처 필드 |
  |---|---|
  | 캐시에서 읽은 입력 | `cache_read_input_tokens`(Anthropic) |
  | 캐시에 쓴 입력 | `cache_creation_input_tokens` |
  | 캐시 안 된 입력 | `input_tokens`(마지막 중단점 뒤) — 총 입력은 세 값의 합 |
  | 출력(생각 포함) | `output_tokens`, 그중 생각 토큰은 `usage.output_tokens_details.thinking_tokens` |
  | OpenAI 추론 토큰 | `output_tokens_details.reasoning_tokens` |
  (Anthropic 프롬프트 캐싱·확장 사고 문서, OpenAI reasoning 가이드에서 직접 읽음)
- **함께 남길 메타(해석)**: 시각, 모델·버전, 기능(요약·검색·번역…), 사용자·팀 ID(개인정보 주의), 요청 ID, 지연 시간, 종료 사유(`stop_reason`/incomplete), 재시도 횟수.
- **볼 것**
  1. 입력 대비 출력 비율, 가장 큰 입력 구성(시스템 프롬프트? 문서? 도구 정의?)
  2. 캐시 적중률 = 읽기 ÷ (읽기+쓰기+비캐시) → [캐시 적중 모니터링](#cache-hit-monitoring)
  3. 생각 토큰 비중이 큰 호출 → effort·예산 조정 → [생각 토큰 예산](#thinking-tokens-budget)
  4. `max_tokens`로 끊기는 비율 → [잘린 출력 처리](#truncated-output-handling)
  5. 재시도로 두 번 청구되는 호출 → [재시도와 지수 백오프](#retry-backoff)
- **스트리밍 주의**: 스트림에서는 `message_delta`의 `usage`가 **누적값**이다(최종 이벤트 값을 기록) → [스트리밍 응답](#streaming-responses).
- **비용 계산**: 칸별 토큰 × 모델별 단가(캐시 쓰기 1.25배·읽기 0.1배 등) → [프롬프트 캐싱과 비용](#prompt-caching-cost). 단가는 자주 바뀌므로 코드에 하드코딩하지 말고 설정으로.
- **보안**: 로그에 프롬프트 원문·개인정보를 저장하지 않거나 마스킹한다.

## 그림으로 보기
```mermaid
flowchart LR
    R["API 응답 usage"] --> L["로그: 모델·기능·토큰 칸별"]
    L --> D["대시보드: 기능별 비용·캐시 적중률"]
    D --> A["낭비 구간 개선"]
```
```mermaid
flowchart TD
    I["총 입력"] --> C1["캐시 읽기"]
    I --> C2["캐시 쓰기"]
    I --> C3["비캐시 입력"]
    O["출력"] --> T["생각 토큰"]
    O --> V["가시 출력"]
```

## 예시
```python
u = response.usage
log.info({"model": response.model, "in": u.input_tokens, "out": u.output_tokens,
          "cache_read": getattr(u, "cache_read_input_tokens", 0),
          "cache_write": getattr(u, "cache_creation_input_tokens", 0)})
```
- 교육 포인트: "AI 비용이 갑자기 늘었어요" 문제를 로그로 원인 추적하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 토큰 사용량 로깅 | 호출별 칸별 기록 |
| [토큰 예산](#token-budget) | 호출 전 한도 관리 |
| [LLM 서빙 모니터링](#llm-serving-monitoring) | 자체 호스팅의 운영 지표 |
| 청구서 | 월 합계만(칸별 정보 없음) |

## 더 읽을거리
- [Prompt caching (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — 사용량 필드(직접 읽음).
- [Extended thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — thinking_tokens 필드(직접 읽음).
- [Reasoning guide (OpenAI)](https://developers.openai.com/api/docs/guides/reasoning) — reasoning_tokens(직접 읽음).
