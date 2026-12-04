# strict tool use

> 도구 정의에 `"strict": true`를 붙이면 Claude의 도구 입력이 JSON Schema를 정확히 따르도록 토큰 생성 자체를 스키마에 맞는 출력으로 제한(grammar-constrained sampling)하는 기능. 잘못된 타입이나 빠진 필수 필드로 코드가 깨지는 일을 막는다.

## 쉽게 말하면
시험지 답안란에 "숫자만 쓸 수 있는 칸"이 인쇄되어 있어 글자를 쓰려 해도 써지지 않는 것과 같다. 모델이 "2" 대신 "two"를 쓰는 실수를 사후에 걸러내는 게 아니라 아예 쓸 수 없게 만든다.

## 자세히
(출처: Claude API 문서 "Strict tool use"를 열어 확인, 2026-12-04. 지원 모델·플랫폼은 문서 표기 기준이며 바뀔 수 있다.)
- **정의(문서)**: 도구 정의에 `strict: true`를 설정하면 Claude의 도구 입력이 JSON Schema와 일치하도록 보장한다. 모델의 토큰 샘플링을 스키마에 맞는 출력으로 제한하는 **grammar-constrained sampling** 기법을 쓴다.
- **왜 필요한가(문서)**: strict 모드가 없으면 호환되지 않는 타입(`2` 대신 `"2"`)을 돌려주거나 필수 필드를 빠뜨려 함수가 깨지고 런타임 오류가 날 수 있다. 예: 예약 시스템이 `passengers: int`를 요구하는데 strict가 없으면 `"two"`나 `"2"`가 올 수 있고, `strict: true`면 항상 `passengers: 2`.
- **켜는 법**: `name`, `description`, `input_schema`와 같은 층의 최상위 속성으로 `"strict": true`. 스키마에는 `"additionalProperties": false`를 두는 예시를 문서가 보여 준다. 사용 가능한 JSON Schema는 일부 부분집합이며 제한 사항은 구조화 출력 문서의 "JSON Schema limitations"를 보라고 안내한다([스키마 미지원 제약](#schema-unsupported-constraints)).
- **보장 내용(문서)**: 도구 `input`이 `input_schema`를 엄격히 따르고, 도구 `name`은 항상 유효(제공한 도구 또는 서버 도구). "검증하고 재시도할 필요가 없다"고 한다.
- **제외**: 컴퓨터 사용·브라우저 사용 도구 묶음(`computer_toolset_20260801`, `browser_toolset_20260801`)에는 `strict: true`를 쓸 수 없고 설정하면 요청이 거부된다.
- **데이터 취급(문서)**: 스키마를 문법으로 컴파일해 마지막 사용 후 최대 24시간 임시 캐시한다. 프롬프트·응답은 API 응답 이후 보관되지 않는다. HIPAA 대상이지만 **PHI(보호 대상 건강 정보)를 스키마 정의**(속성 이름, enum·const 값, pattern 정규식)에 넣으면 안 된다.
- **함께 쓰기**: `tool_choice` 관련 안내에서 문서는 강제 도구 호출이 지원되지 않는 모델에서 `auto`와 strict tool use를 조합해 스키마에 맞는 입력을 보장하라고 한다. 앞서 본 enum·`input_examples`도 스키마 쪽 방어다([열거형 파라미터](#enum-parameters)).
- **한계(제안)**: strict는 **형식**을 보장할 뿐 값이 **의미상 맞는지**(날짜가 올바른지, 존재하는 ID인지)는 보장하지 않는다. 의미 검증은 도구 구현에서 한다([서버 측 검증](#server-side-validation)).

## 그림으로 보기
```mermaid
flowchart TD
  S["도구 input_schema + strict:true"] --> G["스키마를 문법으로 컴파일"]
  G --> M["모델 토큰 생성: 문법에 맞는 토큰만 허용"]
  M --> V["input은 항상 스키마 일치"]
```
```mermaid
flowchart LR
  N["strict 없음: 타입 오류·필드 누락 가능 → 검증·재시도"] --- Y["strict 있음: 형식 보장 · 의미 검증은 별도"]
```

## 예시
```json
{"name":"get_weather","strict":true,
 "input_schema":{"type":"object",
  "properties":{"location":{"type":"string"},
   "unit":{"type":"string","enum":["celsius","fahrenheit"]}},
  "required":["location"],"additionalProperties":false}}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| strict tool use | 생성 단계에서 스키마 일치를 보장 |
| [열거형 파라미터](#enum-parameters) | 스키마 안에서 값 범위를 제한 |
| [서버 측 검증](#server-side-validation) | 의미까지 확인하는 도구 쪽 검증 |
| [스키마 미지원 제약](#schema-unsupported-constraints) | strict가 지원하지 않는 스키마 기능 |

## 더 읽을거리
- [Strict tool use (Claude API Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) — strict 설정, 보장, 데이터 취급(열어서 확인).
