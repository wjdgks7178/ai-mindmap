# Structured Outputs strict 모드

> LLM이 글자를 만들어 내는 단계에서부터 JSON 스키마에 맞는 출력만 나오도록 강제하는 API 기능. "프롬프트로 부탁"하는 것이 아니라 모양을 어길 수 없게 막는 방식이라 JSON 파싱 실패가 사라진다.

## 쉽게 말하면
빈칸 채우기 양식과 백지의 차이다. 백지에 "표 형식으로 써 주세요"라고 부탁하면 가끔 어긋나지만, 칸이 이미 그려진 양식에는 칸 안에만 쓸 수 있다. strict 모드는 모델에게 칸이 그려진 양식을 주는 것이다. 다만 칸에 쓴 내용이 업무상 맞는지는 별개다.

## 자세히
(OpenAI와 Anthropic 공식 문서 직접 확인 2026-12. 문서 일부는 길이 때문에 끝까지 읽지 못했다.)
- **Anthropic(Claude)**: 요청에 `output_config.format`으로 `type: "json_schema"`와 스키마를 보낸다. 도구 호출에는 도구에 `strict: true`를 붙인다. 둘을 따로·함께 쓸 수 있다. 보장: JSON 문법 오류 없음, 필드 타입·필수 항목 일치, 스키마 위반으로 인한 재시도 불필요. 두 기능을 함께 쓰면 최종 JSON 전에 `tool_use` 블록이 먼저 올 수 있으니 블록 종류를 확인한다.
- **OpenAI**: `text.format`에 `type: "json_schema"`와 `strict: true`. 예제는 `additionalProperties: false`와 모든 속성을 `required`에 나열한다. 안전상 거절은 `refusal` 항목으로 오며 스키마를 따르지 않을 수 있으므로 파싱 전에 확인한다. `max_output_tokens`로 잘린 불완전 응답도 직접 처리해야 한다. JSON 모드는 유효한 JSON만 보장하고 스키마 준수는 보장하지 않는다. Structured Outputs는 `gpt-4o-2024-08-06` 이후 모델에서 지원한다고 문서가 적는다.
- **스키마 제약(Claude 기준)**: 지원 — 기본 타입, `enum`/`const`, `anyOf`·`allOf`(제한), `$ref`/`$defs`, 일부 문자열 형식(date-time·email·uri·uuid 등), `required`, 객체마다 `additionalProperties: false`. 미지원(400 오류) — 재귀 스키마, `oneOf`, `not`, 외부 `$ref`, `minimum`/`maximum`/`minLength`/`maxLength` 같은 수치·길이 제약, 복잡한 정규식. SDK 도우미는 미지원 제약을 설명 문구로 옮기고 응답을 원래 스키마로 다시 검증한다(원시 스키마를 직접 보내면 이 처리가 없다).
- **주의점**: 새 스키마의 첫 요청은 문법 컴파일 때문에 느리다. Claude 문서는 컴파일된 문법을 마지막 사용 후 24시간 캐시하고, 스키마 구조를 바꾸면 캐시가 무효화되며, 포맷 설명 때문에 입력 토큰이 늘고 `format`을 바꾸면 프롬프트 캐시도 무효화된다고 적는다. 파이썬 `dict`나 Zod `z.record()`는 빈 객체만 허용하는 스키마가 되니 키가 정해진 모델을 쓴다.
- **한계**: 형식은 보장해도 **값의 정확성**은 보장하지 않는다. 날짜가 형식은 맞아도 틀린 날일 수 있어 [의미·업무 규칙 검증](#semantic-validation-rules)이 따로 필요하다. 상위 개념은 [스키마 검증](#schema-validation).

## 그림으로 보기
```mermaid
flowchart LR
  S["JSON 스키마"] --> G["문법으로 컴파일"]
  G --> D["토큰 생성 때 허용 토큰만 선택"]
  D --> O["스키마에 맞는 JSON"]
  O --> V["업무 규칙 검증은 별도"]
```
```mermaid
flowchart TD
  A["프롬프트로 JSON 부탁"] --> B["가끔 형식 오류, 재시도"]
  C["strict 구조화 출력"] --> D["형식 오류 없음"]
  D --> E["값의 정확성은 여전히 검증 필요"]
```

## 예시
메일에서 `name`, `email`, `plan_interest`, `demo_requested`(불리언) 네 칸만 뽑는 스키마를 주면 항상 이 네 필드를 가진 JSON이 돌아온다(Claude 문서 예). 반환된 이메일 주소가 실제로 존재하는지는 별도 코드로 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON 모드 | 유효한 JSON만 보장, 스키마 준수는 아님 |
| Structured Outputs strict | 스키마까지 강제 |
| 함수·도구 호출 | 모델이 도구를 부르는 용도, strict로 인자도 검증 가능 |
| [스키마 검증](#schema-validation) | 받은 뒤 검사, strict는 생성 단계 강제 |

## 더 읽을거리
- [Structured outputs (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 설정·지원 스키마·주의점(직접 확인).
- [Structured Outputs (OpenAI 문서)](https://developers.openai.com/api/docs/guides/structured-outputs) — strict·refusal·JSON 모드와 차이(직접 확인, 일부만).
