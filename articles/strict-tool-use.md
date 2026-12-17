# 엄격한 도구 사용 (strict tool use)

> 도구 정의에 `strict: true`를 붙이면 모델이 부르는 **도구 이름과 입력 인자가 JSON 스키마를 반드시 따르도록 보장**한다. `"2"` 대신 `2`처럼 타입이 어긋나는 호출을 막는다.

## 쉽게 말하면
식당 주문서에 "인원수: ___명" 칸이 있는데 손님이 "두 명쯤"이라고 적으면 주방이 헷갈린다. strict는 주문서를 **숫자만 쓸 수 있는 칸**으로 바꿔 주는 것이다. 칸의 모양은 보장하지만, 그 숫자가 적절한지는 따로 확인해야 한다.

## 자세히
(Anthropic *Strict tool use* 문서, 2026-12-17에 직접 읽음)
- **켜는 법**: 도구 정의 최상위에 `"strict": true`를 `name`·`description`·`input_schema`와 나란히 둔다. 스키마에는 `additionalProperties: false`를 둔다.
- **보장**: 도구 `input`이 `input_schema`를 엄격히 따르고 `name`은 항상 유효(제공한 도구 또는 서버 도구). 문서는 "검증하고 재시도할 필요가 없다"고 설명한다. 예: `passengers: int`일 때 `"two"`·`"2"`가 아닌 `2`.
- **제약**: 지원하는 JSON Schema는 일부만. 재귀 스키마·`oneOf`·숫자/문자열 길이 제약 등은 미지원(→ [스키마 하위 집합 한계](#schema-subset-limits)). 한 요청에서 strict 도구는 **최대 20개**, 선택(optional) 파라미터 합계 **24개**, union 타입 파라미터 **16개**를 넘으면 400(구조화 출력 문서). computer use·browser use 툴셋 항목은 `strict: true`를 받지 않고 요청이 거부된다.
- **함께 쓰기**: `output_config.format`(JSON 출력)과 같은 요청에서 병용 가능. 응답은 `tool_use` 또는 JSON `text` 둘 중 하나일 수 있어 둘 다 처리해야 한다.
- **보장하지 않는 것**: 값이 **의미상 맞는지**(날짜가 과거인지, 금액이 허용 범위인지)는 검증하지 않는다 → [이음매 단언](#pipeline-seam-points).
- **개인정보**: 스키마는 문장 데이터와 달리 최대 24시간 캐시된다. 스키마의 속성 이름·enum·pattern에 PHI(보호 대상 건강정보)를 넣지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
    S["도구 정의 + strict: true"] --> G["스키마를 문법으로 컴파일"]
    G --> M["모델이 문법 안에서만 생성"]
    M --> T["tool_use: 타입 보장된 입력"]
    T --> A["앱의 값 범위 단언"]
```
```mermaid
flowchart TD
    N["strict 없음"] --> N1["passengers: '2' 가능"] --> N2["파싱 오류·재시도"]
    Y["strict: true"] --> Y1["passengers: 2 보장"] --> Y2["바로 실행"]
```

## 예시
```json
{"name":"search_flights","strict":true,
 "input_schema":{"type":"object",
  "properties":{"destination":{"type":"string"},
   "departure_date":{"type":"string","format":"date"},
   "passengers":{"type":"integer","enum":[1,2,3,4,5,6,7,8,9,10]}},
  "required":["destination","departure_date"],"additionalProperties":false}}
```
모든 도구를 strict로 하기보다, 잘못된 인자가 실제 피해를 주는 도구(결제·예약)에 우선 적용하면 복잡도 한도를 아낀다(문서의 팁).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [구조화 출력](#structured-outputs) | 모델의 **응답 형식** 보장. strict는 **도구 호출 인자** 보장 |
| [제약 디코딩](#constrained-decoding) | 둘의 바탕 기술(문법으로 생성 제한) |
| [JSON 스키마](#json-schema) | 규칙을 적는 언어 |
| 값 검증 | 스키마가 못 막는 의미 오류는 코드로 |

## 더 읽을거리
- [Strict tool use (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) — 설정 방법·보장·제외 대상(직접 읽음).
- [Structured outputs (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 스키마 한계·복잡도 한도(직접 읽음).
