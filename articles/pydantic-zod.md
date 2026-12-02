# Pydantic과 Zod

> 데이터의 모양을 JSON 문서 대신 **코드로 정의**하면 검증과 타입 정보, JSON Schema 생성까지 한꺼번에 얻는 라이브러리. 파이썬은 Pydantic, 타입스크립트·자바스크립트는 Zod가 대표적이다. LLM 구조화 출력을 다룰 때 자주 쓴다.

## 쉽게 말하면
양식을 손으로 그리는 대신 "이 칸은 글자, 이 칸은 0 이상의 숫자"라고 코드로 쓰면 양식 도안(JSON Schema)과 검수 담당(검증기)이 자동으로 생긴다. 같은 정의가 개발자에게는 자동완성, 데이터에는 검사, LLM에게는 출력 양식이 된다.

## 자세히
(Zod 공식 사이트 직접 확인, pydantic 2.14.4를 설치해 아래 동작을 직접 실행해 확인. 2026-12.)
- **Pydantic(파이썬)**: 클래스에 타입 힌트와 제약을 선언한다. 직접 실행한 예:
  ```python
  class Customer(BaseModel):
      name: str = Field(min_length=1)
      age: int | None = Field(default=None, ge=0, le=150)
      plan: Literal["free","pro"]
      tags: list[str] = Field(default_factory=list)
  ```
  - `Customer.model_json_schema()`가 `properties`·`required`·`enum`·`minLength`·`minimum`·`maximum`이 담긴 JSON Schema를 만든다(`plan`은 `enum`으로, `age`는 `anyOf` 정수/null로). [JSON Schema 키워드](#json-schema-keywords)와 일대일로 이어진다.
  - `model_validate({"name":"Kim","plan":"pro","age":"30"})`는 문자열 `"30"`을 정수 30으로 **변환(coercion)**해 통과시켰다(기본 설정의 동작).
  - 잘못된 데이터는 `ValidationError`를 내고 `errors()`에서 위치와 유형(`string_too_short`, `greater_than_equal`, `literal_error`)과 메시지를 얻는다. 이 메시지를 모델에 되먹임해 재요청할 수 있다([검증 오류 되먹임](#validation-error-feedback)).
  - `model_validate_json(...)`으로 JSON 문자열을 곧바로 검증한다. 누락된 선택 필드는 기본값(`age=None`, `tags=[]`)이 채워진다.
- **Zod(타입스크립트)**: 문서에 따르면 TypeScript 우선 검증 라이브러리다. `z.object({ name: z.string() })`로 스키마를 정의하고 `parse`(실패 시 예외), `safeParse`(결과 객체 반환)로 검증한다. `z.infer`로 스키마에서 **정적 타입**을 뽑아 타입과 검증이 한 정의에서 나온다. 외부 의존성이 없고 코어 번들이 약 2kB(gzip), Node와 최신 브라우저에서 동작, 불변 API, `z.toJSONSchema`로 JSON Schema 변환. 요구 사항은 TypeScript 5.5 이상과 `strict: true`이며 현재 주 버전은 Zod 4(문서 기준 최신 4.6).
- **LLM 구조화 출력에서의 위치**: 두 라이브러리 모두 SDK 도우미와 연결되어, 모델 객체를 넘기면 스키마를 만들어 보내고 결과를 검증된 객체로 돌려준다(예: Claude SDK의 `parse()`·`zodOutputFormat()`). 단 제공자가 지원하지 않는 제약은 도우미가 설명 문구로 옮기는 변환이 일어난다([Structured Outputs strict](#structured-outputs-strict)).
- **주의(이 지도의 정리)**: 자동 변환(coercion)은 편리하지만 `"30"`처럼 틀린 타입을 조용히 고쳐 줄 수 있으니 엄격 모드가 필요한지 정한다. 스키마 라이브러리는 형식만 검사하므로 값의 의미는 [의미·업무 규칙 검증](#semantic-validation-rules)이 따로 필요하다. 파이썬 `dict`/Zod `record`는 키가 정해지지 않아 구조화 출력에서 문제가 될 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  C["코드로 스키마 정의: Pydantic·Zod"] --> J["JSON Schema 생성"]
  C --> V["데이터 검증"]
  C --> T["타입 정보: 자동완성"]
  J --> L["LLM에게 출력 양식으로 전달"]
```
```mermaid
sequenceDiagram
  participant M as LLM
  participant A as 앱
  M-->>A: JSON 문자열
  A->>A: model_validate_json
  A-->>A: 객체 또는 ValidationError
```

## 예시
파이썬 앱이 메일에서 `name`, `plan`, `tags`를 뽑아야 한다. `Customer` 클래스를 정의하고 그 JSON Schema를 모델에 주어 출력 형식을 맞추게 한 뒤, 받은 JSON을 `model_validate_json`으로 검증한다. 실패하면 오류 목록을 그대로 재요청 프롬프트에 붙인다(위 실행 결과의 오류 형식 기준).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Pydantic | 파이썬용 코드 기반 스키마·검증 |
| Zod | TypeScript용 코드 기반 스키마·검증 |
| JSON Schema | 언어와 무관한 문서 형식, 두 라이브러리가 생성 가능 |
| [스키마 검증](#schema-validation) | 이 도구들이 수행하는 행위 |

## 더 읽을거리
- [Zod 공식 사이트](https://zod.dev/) — 기능과 사용법(직접 확인).
- [Pydantic 문서](https://docs.pydantic.dev/) — 모델·검증기(본 글의 동작은 직접 실행으로 확인, 문서 일부는 [의미 검증](#semantic-validation-rules) 작성 때 확인).
