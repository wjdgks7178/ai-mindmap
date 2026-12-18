# JSON 모드 vs 구조화 출력

> **JSON 모드**는 "JSON 형태로 답하라"를 요청하는 약한 방식이고, **구조화 출력(structured outputs)**은 **JSON 스키마를 지정해 응답이 그 스키마에 맞도록 강제**하는 방식이다. 프롬프트로 "JSON만 출력해"라고 부탁하는 것은 최선 노력(best-effort)이라 문법 오류·필드 누락·잡설이 섞일 수 있다.

## 쉽게 말하면
식당에서 "도시락 좀 담아 주세요"(JSON 모드·프롬프트 부탁)와 "칸이 나뉜 도시락 용기에 담아 주세요"(스키마 강제)의 차이다. 칸막이가 있으면 반찬이 섞이지 않는다. 다만 용기가 가득 차면(출력 한도) 담다가 멈출 수 있다.

## 자세히
(Anthropic 문서 "Structured outputs"의 앞 100,000자를 2026-12-18에 읽음. 뒷부분은 읽지 못했다)
- **두 부분(따로·같이 사용 가능)**
  | | JSON outputs | Strict tool use |
  |---|---|---|
  | 제어 대상 | 최종 응답 형식 | 도구 이름과 입력 파라미터 |
  | 설정 | `output_config.format`(`type: "json_schema"`) | 도구에 `strict: true` |
  | 결과 위치 | 응답의 text 블록 | `tool_use` 블록의 `input` |
  둘을 같이 쓰면 "보장된 유효 도구 호출 + 구조화된 최종 답"이 한 요청에서 가능하다.
- **보장**: 문서는 출력이 항상 유효하고 타입이 맞으며 스키마 위반으로 인한 재시도가 필요 없다고 설명한다. strict tool use가 JSON 출력과 "같은 문법 파이프라인"을 쓴다고 하며 이는 제약 디코딩을 시사하나, 읽은 범위에는 메커니즘 설명이 없다.
- **스키마 제약**: SDK 도우미는 지원하지 않는 제약(`minimum`·`maximum`·`minLength`·`maxLength`)을 보낼 스키마에서 빼고 필드 설명에 덧붙이며, 모든 객체에 `additionalProperties: false`를 넣고, 문자열 `format`은 지원 목록으로 거른다. 도우미는 응답을 **원래 제약으로 로컬 검증**한다. 지원 키워드 전체 목록은 문서 확인.
- **편의 함수**: Python `client.messages.parse(..., output_format=PydanticModel)` → `response.parsed_output`. TypeScript는 `zodOutputFormat`·`jsonSchemaOutputFormat`.
- **함정**: 키가 정해진 필드에 `dict`나 `z.record()`를 쓰면 `properties`가 빈 객체로 전달돼 `{}`만 나올 수 있다. 중첩 모델·`z.object()`를 쓴다.
- **여전히 챙길 것(일반 원칙)**: `max_tokens`로 잘린 응답은 파싱 불가일 수 있으니 [stop_reason](#stop-reason)을 먼저 확인한다. 거절 응답은 스키마와 안 맞을 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    subgraph P["프롬프트로 부탁"]
        p1["JSON만 출력해"] --> p2["오류·잡설 가능"] --> p3["재시도 로직 필요"]
    end
    subgraph S["구조화 출력"]
        s1["JSON 스키마 지정"] --> s2["스키마 준수 응답"] --> s3["바로 파싱"]
    end
```
```mermaid
flowchart TD
    R["응답 도착"] --> C{"stop_reason?"}
    C -->|"end_turn"| J["스키마대로 파싱"]
    C -->|"max_tokens"| T["잘림: 한도 상향 후 재시도"]
    C -->|"refusal"| F["스키마와 다를 수 있음: 별도 처리"]
```

## 예시
```python
class ContactInfo(BaseModel):
    name: str; email: str; plan_interest: str; demo_requested: bool

r = client.messages.parse(model="claude-opus-5-5", max_tokens=1024,
        messages=[{"role": "user", "content": "..."}], output_format=ContactInfo)
print(r.parsed_output)
```
- 영업 메일에서 이름·이메일·관심 요금제·데모 요청 여부를 뽑아 CRM에 바로 넣는 자동화.
- 교육 포인트: "AI에게 형식을 부탁하는 것"과 "형식을 강제하는 것"의 차이를 표로 보여 주면 업무 자동화 설계에 바로 쓰인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프롬프트로 JSON 요청 | 최선 노력, 검증·재시도 필요 |
| 구조화 출력 | 스키마 강제, 파싱 가능 보장(잘림 등 예외는 별도) |
| strict tool use | 도구 호출 입력을 스키마에 강제 |
| [strict 도구 사용](#strict-tool-use) | 도구 호출 입력 스키마를 강제하는 기능 |

## 더 읽을거리
- [Structured outputs (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 두 방식 표, 스키마 제약, parse 예제, 함정을 확인(앞 100,000자).
