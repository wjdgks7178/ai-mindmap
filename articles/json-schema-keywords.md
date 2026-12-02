# JSON Schema 주요 키워드

> JSON 데이터가 지켜야 할 모양을 설명하는 JSON Schema에서, 값의 종류와 범위·필수 여부·허용 목록을 정하는 핵심 규칙 단어들(`type`, `properties`, `required`, `enum`, `minimum`, `items` 등).

## 쉽게 말하면
서류 양식의 안내문과 같다. "이름 칸은 글자, 나이 칸은 0 이상의 정수, 요금제 칸은 free 또는 pro 중 하나, 이름과 요금제는 꼭 적을 것, 그 밖의 칸은 만들지 말 것." 각 안내문이 키워드 하나씩이다.

## 자세히
(json-schema.org "Understanding JSON Schema"의 object 참조와 jsonschema(파이썬) 라이브러리 실행 결과 직접 확인 2026-12. 키워드 이름은 드래프트(버전)마다 조금씩 다르다.)
- **객체 키워드(문서)**:
  - `properties`: 속성 이름 → 검사 스키마. 여기 없는 속성은 이 키워드가 무시한다.
  - `required`: 반드시 있어야 하는 속성 이름 배열. 값이 `null`인 것은 "없음"과 다르며 타입 검사에서 걸릴 수 있다.
  - `additionalProperties`: `properties`·`patternProperties`에 없는 **추가 속성** 처리. 기본은 허용, `false`면 추가 속성을 거부, 스키마 값이면 각 추가 속성 값을 그 스키마로 검사한다.
  - `patternProperties`: 정규식 → 스키마. 패턴은 고정되지 않아 이름 어디든 맞을 수 있으므로 `^...$`로 감싸는 것이 명확하다.
  - `minProperties`/`maxProperties`: 속성 개수 제한.
  - **`allOf`와 `additionalProperties:false`의 함정(문서)**: 이 키워드는 자기 서브스키마에 선언된 속성만 안다. `allOf`로 합치면 다른 서브스키마의 속성이 "추가"로 취급되어 정상 데이터가 실패할 수 있다. 해결로 상속하는 스키마에서 속성을 다시 선언하거나 드래프트 2019-09의 `unevaluatedProperties`를 쓴다.
- **그 밖의 자주 쓰는 키워드(일반 지식, 아래 실행으로 확인)**: `type`(string·integer·array 등), `enum`(허용 값 목록), `minimum`/`maximum`(수 범위), `minLength`/`maxLength`(문자열 길이), `items`(배열 원소 스키마), `minItems`·`uniqueItems`(배열 개수·중복 금지), `format`(email·date 등).
- **직접 실행해 본 것(jsonschema, Draft 2020-12)**: 위 규칙을 한 스키마에 넣고 네 가지 데이터를 검사했다.
  - 올바른 데이터는 통과.
  - `{"name":"","plan":"gold","age":-1,"tags":[],"extra":1}` → `additionalProperties`(extra), `minimum`(age), `minLength`(name), `enum`(plan), `minItems`(tags) 다섯 규칙이 각각 실패로 보고되었다.
  - `{"plan":"free"}` → `required`(name 없음) 실패.
  - **`"email":"not-an-email"`은 통과했다.** `format`은 기본적으로 **검증하지 않고 주석으로만 취급**된다(포맷 검사기를 따로 켜야 함). 이 동작은 해당 라이브러리 기본 설정에서 관찰한 것이며 구현마다 다를 수 있다.
- **LLM 구조화 출력과의 관계**: Claude의 구조화 출력은 `minimum`·`maxLength` 같은 일부 키워드를 지원하지 않아 400 오류가 난다는 문서가 있다([Structured Outputs strict](#structured-outputs-strict)). 지원 범위는 제공자마다 다르니 확인한다.
- **더 나아가**: 코드로 스키마를 정의하는 [Pydantic과 Zod](#pydantic-zod), 형식 밖 규칙은 [의미 검증](#semantic-validation-rules).

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터"] --> V["스키마 검증기"]
  S["스키마: type·required·enum·minimum·items"] --> V
  V -->|통과| OK["유효"]
  V -->|실패| E["오류 목록: 규칙·위치"]
```
```mermaid
flowchart TD
  K["키워드"] --> O["객체: properties·required·additionalProperties"]
  K --> N["수: minimum·maximum"]
  K --> S["문자열: minLength·pattern·format"]
  K --> A["배열: items·minItems·uniqueItems"]
  K --> M["선택: enum"]
```

## 예시
고객 등록 스키마: `name`(문자열, 1자 이상)·`plan`(`free` 또는 `pro`)을 필수로, `age`(0~150 정수)와 `tags`(문자열 배열, 1개 이상, 중복 금지)를 선택으로, 정의 밖 필드는 금지(`additionalProperties:false`)했다. 폼 입력이나 LLM 출력이 이 스키마로 검증된다(위 실행 결과와 같은 구성).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON Schema | 데이터 모양 규칙을 JSON으로 기술 |
| 키워드 | 규칙 하나(`required`, `enum` 등) |
| `format` | 기본은 주석, 검증하려면 설정 필요 |
| [스키마 검증](#schema-validation) | 스키마로 데이터를 검사하는 행위 |

## 더 읽을거리
- [Understanding JSON Schema: object](https://json-schema.org/understanding-json-schema/reference/object) — properties·required·additionalProperties(직접 확인, 1차 출처).
- [json-schema (파이썬 jsonschema)](https://python-jsonschema.readthedocs.io/) — 검증 라이브러리(이번 실행에 사용, 문서는 열어 보지 않음).
