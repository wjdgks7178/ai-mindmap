# 스키마 미지원 제약

> 구조화 출력·strict tool use가 지원하는 JSON Schema는 일부 부분집합이라, `minimum`·`maxLength` 같은 일부 제약은 생성 단계에서 강제되지 않는다. 지원되지 않는 기능을 쓰면 오류가 나거나 SDK가 제약을 설명문으로 옮기고 응답 뒤에 따로 검증한다.

## 쉽게 말하면
시험 답안란에 "숫자만 쓰는 칸"은 인쇄할 수 있지만 "1에서 9 사이"라는 범위까지는 인쇄가 안 되는 양식이다. 범위는 채점관(코드)이 따로 확인해야 한다. 양식이 지원하지 않는 규칙을 억지로 인쇄하려 하면 인쇄 자체가 거부된다.

## 자세히
(출처: Claude API 문서 "Structured outputs"의 "JSON Schema limitations" 절을 열어 확인, 2026-12-04. 이 페이지의 앞부분 약 10만 자 범위를 읽었다. 지원 목록은 바뀔 수 있다.)
- **지원(문서)**: 타입(object·array·string·integer·number·boolean·null), `enum`·`const`(문자열·숫자·불리언·null만), `anyOf`·`allOf`(일부 예외), `$ref`·`$defs`·`definitions`, `default`·`required`, `additionalProperties`(객체에서 반드시 `false`), 문자열 형식(`date-time`, `time`, `date`, `duration`, `email`, `hostname`, `uri`, `ipv4`, `ipv6`, `uuid`), 배열 `minItems`(0 또는 1만).
- **미지원(문서)**: 재귀 스키마, `oneOf`(대신 `anyOf`)·`not`, `type`·`properties`와 같은 객체에 있는 `anyOf`, 충돌하는 `allOf`, enum 안의 복합 타입, 외부 `$ref`, **숫자 제약**(`minimum`, `maximum`, `multipleOf`), **문자열 제약**(`minLength`, `maxLength`), `minItems` 0·1 외의 배열 제약, `additionalProperties`를 `false` 외로 설정.
- **오류**: 미지원 기능을 쓰면 **400 오류**가 반환된다.
- **정규식 패턴 제한**: 역참조, 전방·후방 탐색, `\b`·`\B`, 복잡한 `{n,m}` 수량자는 미지원.
- **SDK의 처리(문서)**: `client.messages.parse()`·`zodOutputFormat()` 같은 도우미가 ① 미지원 제약을 요청에서 제거하고 필드 **설명문으로 옮기고** ② 모든 객체에 `additionalProperties: false`를 추가하고 ③ 문자열 형식을 지원 목록으로 거른다. 응답을 검증하는 도우미는 **원래 스키마의 제약**(예: `minimum: 100`)으로 클라이언트에서 다시 검사한다. TypeScript에서 `jsonSchemaOutputFormat()`에 `{ transform: false }`를 주면 스키마를 그대로 보내고 검증을 건너뛴다.
- **실무 규칙(제안)**: 숫자 범위·문자열 길이 같은 제약은 생성 단계 보장이 아니라고 보고 **받은 뒤 코드로 검증**한다([Pydantic·Zod 검증](#pydantic-zod-validation)). 범위가 작은 정수는 앞서 본 `enum`(예: 1~10)으로 표현하면 지원 범위 안에서 강제할 수 있다([열거형 파라미터](#enum-parameters)).
- **설명문의 역할**: 제약을 설명문으로 옮기는 것은 모델에 힌트를 줄 뿐 보장이 아니다.

## 그림으로 보기
```mermaid
flowchart TD
  S["원래 스키마: minimum·maxLength 포함"] --> T["SDK 변환: 미지원 제약 제거 → 설명문으로 이동"]
  T --> G["생성 단계: 지원 범위만 강제"]
  G --> V["응답 후 클라이언트 검증: 원래 제약으로 재검사"]
```
```mermaid
flowchart LR
  OK["지원: 타입·enum·required·date 형식·minItems 0/1"] --- NO["미지원: minimum·maxLength·oneOf·재귀 → 400 또는 사후 검증"]
```

## 예시
```json
{"type":"object","properties":{
  "passengers":{"type":"integer","enum":[1,2,3,4,5,6,7,8,9,10]},
  "departure_date":{"type":"string","format":"date"}},
 "required":["passengers","departure_date"],"additionalProperties":false}
```
`"minimum":1,"maximum":10` 대신 `enum`으로 범위를 표현해 지원 범위 안에서 강제한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스키마 미지원 제약 | 생성 단계에서 강제되지 않는 규칙 |
| [strict tool use](#strict-tool-use-flag) | 지원 범위의 스키마를 강제 |
| [Pydantic·Zod 검증](#pydantic-zod-validation) | 사후에 전체 제약을 검증 |
| [열거형 파라미터](#enum-parameters) | 범위를 enum으로 대체 |

## 더 읽을거리
- [Structured outputs (Claude API Docs)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — JSON Schema limitations(앞부분 열어서 확인).
