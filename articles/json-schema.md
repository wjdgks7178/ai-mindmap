# JSON 스키마

> JSON 데이터가 어떤 모양이어야 하는지(필드 이름·타입·필수 여부·허용 값)를 JSON으로 적어 둔 규격. 프로그램이 데이터를 자동으로 검사할 수 있고, LLM에게 출력 형식을 알려 줄 때도 쓴다.

## 쉽게 말하면
설문지 양식이다. "이름: 글자, 나이: 숫자, 동의 여부: 예/아니오"라고 양식을 정해 두면, 제출된 설문이 양식에 맞는지 기계가 한눈에 검사한다. 사람마다 다른 형태로 답을 내면 처리할 수 없기 때문이다.

## 자세히
(JSON Schema 공식 사이트 "Understanding JSON Schema", OpenAI Structured Outputs 가이드, 직접 확인 2026-12.)
- **정의**: 다른 JSON 데이터의 구조를 설명하는 JSON 형식의 **선언적 규격**. 프로그램이 아니라 데이터다. 기록이 스키마에 맞는지 검증 도구가 자동으로 확인한다. 어떤 필드가 기대되고 값이 어떻게 표현되는지 정해 두므로 "사람 기록"을 받는 프로그램이 무엇을 받을지 안다.
- **기본 키워드**: `type`(값의 종류: object, string, number, array, boolean …), `properties`(각 필드와 그 타입). 공식 예: 최상위가 객체이고 `first_name`·`last_name` 문자열, `birthday`는 `format: date`, `address`는 중첩 객체. `address`를 하나의 문자열로 주면 검증에 실패한다.
- **자주 쓰는 키워드(일반 지식, 이번에 공식 페이지에서 직접 확인하지는 않음)**: `required`(필수 필드), `enum`(허용 값 목록), `minimum`/`maximum`(숫자 범위), `items`(배열 요소), `description`(설명).
- **한계**: 스키마는 모든 규칙을 표현하지 못한다. 값 사이의 관계처럼 임의 코드가 필요한 규칙은 일반 프로그래밍 언어로 **의미 검증**을 따로 한다(공식 문서).
- **LLM과의 연결**: OpenAI의 Structured Outputs는 모델의 응답이 제공한 JSON Schema를 따르도록 제약한다. Python은 Pydantic, JavaScript는 Zod로 스키마를 정의하고 타입이 있는 결과를 받는다. `strict: true`로 스키마 준수를 강제하고 JSON 모드(유효한 JSON만 보장)와 구분한다. 도구 호출(function calling)의 인자 정의에도 JSON Schema가 쓰인다.
- **좋은 스키마 습관(제안)**: ① 필드 이름과 `description`을 명확하게(모델이 읽는다) ② 선택지는 `enum`으로 닫는다 ③ 필수 필드를 명시 ④ 불필요한 중첩을 줄인다 ⑤ 스키마도 버전 관리하고 변경 시 하위 호환을 확인한다.
- **바이브코딩 활용**: API 요청·응답, 설정 파일, LLM 출력의 형식 규약을 스키마 한 파일로 두고 서버·클라이언트·테스트가 함께 쓰게 하면 AI가 만든 코드와 데이터 사이의 불일치를 빨리 잡는다([스키마 검증](#schema-validation)).

## 그림으로 보기
```mermaid
flowchart LR
  S["JSON 스키마(규칙)"] --> V["검증기"]
  D["JSON 데이터"] --> V
  V -->|"통과"| OK["처리"]
  V -->|"실패 + 오류 메시지"| E["수정·재시도"]
```
```mermaid
flowchart TD
  T["type: object"] --> P["properties"]
  P --> F1["first_name: string"]
  P --> F2["birthday: string, format date"]
  P --> F3["address: object"]
  F3 --> F31["city: string"]
```

## 예시
```json
{
  "type": "object",
  "required": ["category", "confidence"],
  "properties": {
    "category": {"enum": ["환불", "배송", "기타"]},
    "confidence": {"type": "number", "minimum": 0, "maximum": 1}
  }
}
```
이 스키마는 문의 분류 결과가 category(세 값 중 하나)와 0~1 사이의 confidence를 반드시 가져야 한다고 말한다(설명용 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON 스키마 | 데이터 구조를 설명하는 규격 |
| JSON 데이터 | 실제 값 |
| [스키마 검증](#schema-validation) | 스키마로 데이터를 검사하는 동작 |
| Pydantic·Zod | 코드로 스키마를 정의하는 라이브러리 |

## 더 읽을거리
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/about) — 정의와 type·properties 예(직접 확인).
- [OpenAI Structured Outputs 가이드](https://developers.openai.com/api/docs/guides/structured-outputs) — 스키마 준수 출력(직접 확인).
