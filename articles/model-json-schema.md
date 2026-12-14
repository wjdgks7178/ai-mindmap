# 스키마 자동 생성

> Pydantic의 `model_json_schema()`와 Zod의 `z.toJSONSchema()`는 **코드로 정의한 모델·스키마에서 JSON Schema를 자동 생성**한다. 같은 정의를 검증과 **LLM 도구·구조화 출력의 스키마**로 함께 쓸 수 있다.

## 쉽게 말하면
회사 서식 파일(코드의 모델)에서 **"이 양식은 이런 칸으로 되어 있다"는 설명서(JSON Schema)**를 자동으로 뽑아 AI에게 건네는 것과 같다. 설명서를 손으로 쓰면 서식과 달라질 수 있지만 자동으로 뽑으면 항상 같다.

## 자세히
(Pydantic 공식 문서 "JSON Schema"와 Zod 공식 문서 "JSON Schema"를 2026-12-14에 읽었다.)
- **Pydantic(문서)**
  - `BaseModel.model_json_schema()`가 모델의 JSON 호환 dict를 반환하고, `TypeAdapter(...).json_schema()`는 임의 타입에 대해 같은 일을 한다. `json.dumps()`로 문자열로 만든다. 데이터 인스턴스를 직렬화하는 `model_dump_json()`과 혼동하지 않는다.
  - **`by_alias`**: 기본은 필드 별칭을 키로 쓴다. `by_alias=False`면 필드 이름.
  - **`mode`**: 기본 `'validation'`(입력 검증용), `'serialization'`(출력용). 예: `Decimal`은 검증 모드에서 숫자 또는 문자열(`anyOf`), 직렬화 모드에서는 문자열.
  - **설명 넣기**: `Field(title=..., description=..., examples=...)`나 `json_schema_extra`. 클래스 docstring이 스키마의 `description`이 된다.
  - **버전**: 출력은 JSON Schema **Draft 2020-12**이며 OpenAPI 3.1.0과 호환된다.
- **Zod(문서)**: `z.toJSONSchema(schema)`가 JSON Schema를 반환한다. 예: `z.object({name: z.string(), age: z.number()})` → `type: "object"`, `properties`, `required`, `additionalProperties: false`.
  - **`target`**: 기본 Draft 2020-12, 그 외 `draft-07`, `draft-04`, `openapi-3.0`.
  - **`io`**: 기본은 스키마의 **출력 타입**, `io: "input"`이면 입력 타입(transform·default가 있을 때 중요).
  - **메타데이터**: `.meta({ title: ... })`의 값이 출력에 복사되며 생성된 키워드보다 우선한다.
  - **JSON으로 표현 불가한 타입**(`bigint`, `date`, `symbol`, `transform`, `custom`)은 기본적으로 **오류**. `unrepresentable: "any"`면 `{}`로, 함수를 주면 케이스별 대체 스키마를 줄 수 있다.
  - **순환·재사용**: 재귀 스키마는 기본 `$ref`, 같은 스키마가 여러 번 나오면 기본은 인라인이고 `reused: "ref"`면 `$defs`로 뺀다.
- **LLM과의 연결(해석)**: 도구 호출·구조화 출력 API는 인자 스키마로 JSON Schema를 받는다. 모델 클래스에서 스키마를 생성하면 **검증 코드와 모델에 알려 주는 스키마가 항상 일치**한다. 설명(description)을 충실히 쓸수록 모델이 필드의 의미를 잘 이해한다(일반 지침).
- **주의**: LLM API마다 지원하는 JSON Schema 부분집합이 달라 일부 키워드(`allOf`, `format` 등)를 거부할 수 있으니 쓰는 API 문서를 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  M["Pydantic 모델 / Zod 스키마"] --> J["JSON Schema 자동 생성"]
  M --> V["런타임 검증"]
  J --> L["LLM 도구·구조화 출력 스키마"]
  L --> O["모델 출력"] --> V
```
```mermaid
flowchart LR
  P["model_json_schema(mode)"] --> P1["validation / serialization"]
  Z["z.toJSONSchema(io)"] --> Z1["output(기본) / input"]
```

## 예시
```python
from pydantic import BaseModel, Field
class Ticket(BaseModel):
    """고객 문의 티켓."""
    title: str = Field(description="한 줄 제목")
    priority: int = Field(description="1(긴급)~3(낮음)")
schema = Ticket.model_json_schema()
```
```ts
const Ticket = z.object({ title: z.string().meta({ description: "한 줄 제목" }) });
const schema = z.toJSONSchema(Ticket);
```
- 교육 소재: "한 번 정의하고 검증·문서·AI 도구 설명으로 재사용"하는 설계.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON Schema | 데이터 모양을 설명하는 표준 형식 |
| Pydantic 모델 | 파이썬에서 검증+타입을 겸하는 클래스 |
| Zod 스키마 | TypeScript에서 검증+타입을 겸하는 객체 |
| [JSON Schema 개요](#json-schema) | 표준 자체 |

## 더 읽을거리
- [JSON Schema (Pydantic)](https://pydantic.dev/docs/validation/latest/concepts/json_schema/) — model_json_schema, mode(직접 읽음).
- [JSON Schema (Zod)](https://zod.dev/json-schema) — z.toJSONSchema 옵션(직접 읽음).
