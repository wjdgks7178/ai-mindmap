# required와 additionalProperties

> JSON Schema에서 `required`는 **반드시 있어야 하는 필드**를, `additionalProperties`는 **스키마에 적지 않은 필드를 허용할지**를 정한다. 두 키워드가 "빠짐"과 "넘침"을 각각 막는다.

## 쉽게 말하면
신청서 양식에서 "빨간 별 표시 칸은 꼭 쓰세요"(required)와 "양식에 없는 칸은 추가하지 마세요"(additionalProperties: false)와 같다. 하나만 있으면 빈칸이나 엉뚱한 칸이 통과한다.

## 자세히
(JSON Schema 공식 "Understanding JSON Schema – object" 확인)
- **`required`**: 반드시 존재해야 할 속성 이름 배열. 하나라도 없으면 무효. `null` 값과 **속성 없음은 다르다** — `email`이 `"type":"string"`이면 `"email": null`은 실패한다.
- **`additionalProperties`**: `properties`·`patternProperties`에 없는 속성에 적용. **기본은 허용**. `false`면 추가 속성 금지, 스키마를 주면 추가 속성 값을 그 스키마로 검사.
- **함정 — `allOf`와 같이 쓸 때**: `additionalProperties`는 **같은 하위 스키마에 선언된 속성만** 인정한다. 기반 스키마를 `allOf`로 합치면 기반의 속성이 "추가"로 취급돼 실패한다. 해결: 초안 2019-09에 추가된 **`unevaluatedProperties`**(하위 스키마에서 평가된 속성을 인정)를 쓰거나 속성을 다시 선언한다.
- **LLM 구조화 출력**: OpenAI 구조화 출력 문서의 예시는 모두 `required` 배열과 `"additionalProperties": false`를 두는 형태다(필수 규칙인지는 확인한 범위 안에서 명시되지 않음 — 지원 스키마 절을 확인할 것). 응답이 거부(refusal)되면 스키마를 따르지 않을 수 있어 별도 `refusal` 필드를 확인해야 한다.
- 실무 팁: 엄격하게 막고 싶으면 `required`(빠짐 방지) + `additionalProperties: false`(오타 필드 방지)를 함께 둔다.

## 그림으로 보기
```mermaid
flowchart TD
  I["입력 JSON"] --> R{"required 필드 모두 있나?"}
  R -->|"아니오"| X1["무효: 필드 누락"]
  R -->|"예"| A{"스키마에 없는 필드 있나?"}
  A -->|"없음"| OK["통과"]
  A -->|"있음"| AP{"additionalProperties"}
  AP -->|"false"| X2["무효: 추가 필드"]
  AP -->|"기본(허용)"| OK
```
```mermaid
flowchart LR
  B["기반 스키마"] --> AO["allOf로 합침"]
  E["확장 스키마 + additionalProperties false"] --> AO
  AO --> P["기반 속성이 추가로 간주되어 실패"]
  P --> U["unevaluatedProperties로 해결"]
```

## 예시
```json
{
  "type": "object",
  "properties": { "name": {"type":"string"}, "email": {"type":"string"} },
  "required": ["name", "email"],
  "additionalProperties": false
}
```
- `{"name":"A","email":"a@x.com"}` 통과 / `{"name":"A"}` 실패(필수 누락) / `{"name":"A","email":"a@x.com","age":3}` 실패(추가 필드).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| required | 있어야 할 것 |
| additionalProperties | 없어야 할 것(목록 밖) |
| `null`과 누락 | 타입 검사 vs 존재 검사가 다르다 |
| [JSON 스키마 검증](#json-schema-validation) | 두 키워드가 속한 큰 개념 |
| [의미 검증 단계](#semantic-validation) | 스키마로 못 잡는 규칙 |

## 더 읽을거리
- [JSON Schema: object](https://json-schema.org/understanding-json-schema/reference/object) — required·additionalProperties·unevaluatedProperties.
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) — 예시와 refusal 처리.
