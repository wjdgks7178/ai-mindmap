# 구조화 출력

> 모델의 답을 **지정한 JSON 스키마에 맞게** 받는 기능. 파싱 실패 없이 코드가 바로 쓸 수 있는 형태가 나온다.

## 쉽게 말하면
자유 서술형 답안 대신 "이름·이메일·희망 요금제·데모 요청 여부" 칸이 인쇄된 양식에만 적게 하는 것이다. 칸이 정해져 있으니 후속 처리가 쉽다.

## 자세히
(Anthropic 문서 *Structured outputs*, platform.claude.com, 2026-12 기준 — 앞 100,000자 직접 읽음)
- **두 가지 기능**: ① **JSON 출력**(`output_config.format`, `type: "json_schema"`): 응답 텍스트가 스키마에 맞는 JSON ② **strict 도구 사용**(도구에 `strict: true`): 도구 이름과 입력이 스키마 검증됨. 독립적으로도, 함께도 쓸 수 있다.
- **요청 예(문서)**: `output_config.format = {"type":"json_schema","schema":{...,"required":[...],"additionalProperties": false}}`. Python SDK에서는 Pydantic 모델을 `client.messages.parse()`의 `output_format`으로 넘기면 `parsed_output`이 검증된 객체로 온다.
- **스키마 처리**: SDK 도우미가 지원되지 않는 제약(`minimum`, `maximum`, `minLength`, `maxLength`)을 제거해 필드 설명으로 옮기고, 모든 객체에 `additionalProperties: false`를 넣으며, 응답은 원래 제약으로 로컬 검증한다. **키가 정해진 객체는 중첩 Pydantic 모델/`z.object()`** 로 쓴다 — `dict`·`z.record()`는 `properties`가 빈 객체가 되어 `{}`만 나온다.
- **둘을 함께 쓸 때**: 모델이 먼저 `tool_use` 블록을 낼 수도, JSON `text` 블록을 낼 수도 있으니 `stop_reason`과 블록 타입을 확인한다.
- **데이터 보존(ZDR)**: 프롬프트·출력은 저장되지 않고 JSON 스키마만 마지막 사용 후 최대 24시간 캐시된다(문서 설명).
- **지원**: Opus 5.5·Sonnet 5.5·Haiku 5.5 등 여러 모델, Claude API·Bedrock·Google Cloud·Foundry 등.
- **이 글이 확인하지 못한 것**: 지원되는 스키마 기능의 전체 한계, 첫 요청 지연, 거절·`max_tokens`로 잘린 경우의 동작(페이지 뒷부분). 사용 전 문서에서 확인한다.
- **강제 호출이 안 되는 모델의 대안**으로도 쓰인다 → [강제 호출의 제약](#forced-tool-limits).

## 그림으로 보기
```mermaid
flowchart LR
    S["JSON 스키마"] --> M["모델"]
    M --> J["스키마에 맞는 JSON 텍스트"]
    J --> P["코드가 바로 사용"]
```
```mermaid
flowchart TD
    F["구조화 출력"] --> A["JSON 출력: 응답 형식 고정"]
    F --> B["strict 도구: 도구 입력 검증"]
```

## 예시
- 이메일에서 정보 추출: `{"name","email","plan_interest","demo_requested"}` 스키마로 영업 리드 정보를 CRM에 자동 입력.
- 교육 포인트: "프롬프트로 JSON으로 답하라고 부탁"과 "스키마 보장"의 차이.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구조화 출력 | 응답을 스키마로 고정 |
| 프롬프트로 JSON 요청 | 형식 보장 없음 |
| [강제 호출](#forced-tool-limits) | 도구 호출을 강제 |
| [도구 스키마 설계](#function-calling-schema) | 도구 입력 정의 |

## 더 읽을거리
- [Structured outputs (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — JSON 출력·strict 도구(앞부분 직접 읽음).
