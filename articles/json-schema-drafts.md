# JSON Schema 드래프트

> JSON Schema는 하나의 고정 버전이 아니라 **여러 "드래프트(초안)" 버전**(draft-04, 06, 07, 2019-09, 2020-12)으로 발전해 왔고, 키워드와 동작이 버전마다 다르다. 스키마를 쓸 때 **어느 드래프트를 가정하는지** 맞춰야 한다.

## 쉽게 말하면
운전면허 시험 규정이 여러 번 개정된 것과 같다. 같은 "신호 위반"도 개정 전후에 기준이 다를 수 있어서, "몇 년도 규정을 적용하나"를 먼저 밝혀야 한다.

## 자세히
(JSON Schema 공식 "Specification" 페이지와 "object", "type/format" 참조를 2026-12-14에 읽었다.)
- **버전 목록(공식 페이지)**: draft-04, draft-06, draft-07, **2019-09**, **2020-12**. 페이지는 **2020-12가 현재 버전**이라고 한다. 릴리스 날짜는 해당 페이지에 적혀 있지 않았다.
- **2020-12의 특징(공식 페이지)**: 날짜 기반 식별자를 쓴다. 사양은 **Core와 Validation**으로 나뉘고, Relative JSON Pointers는 따로 게시된다. 메타 스키마를 완전히 구성하려면 추가 어휘(vocabulary) 스키마 파일이 필요하다. 2020-12용 Hyper-Schema 초안은 없다.
- **키워드가 생기거나 바뀐 예(위 문서들의 버전 표기)**
  | 키워드·형식 | 도입 |
  |---|---|
  | `uri-reference`, `uri-template`, `json-pointer` format | draft 6 |
  | `time`, `date`, `iri`, `idn-email`, `regex` format | draft 7 |
  | `duration`, `uuid` format, **`unevaluatedProperties`** | 2019-09 |
- **차이가 만드는 문제(해석)**
  1. 같은 스키마가 검증기·API에 따라 **다르게 해석**되거나 키워드가 **무시**된다.
  2. LLM 구조화 출력 API나 도구 스키마는 **지원하는 키워드 부분집합**과 드래프트가 제한되어 있을 수 있다. [unevaluatedProperties](#unevaluated-properties)처럼 최신 키워드는 지원하지 않을 수 있다.
  3. Pydantic은 2020-12를 따른다고 문서가 밝힌다(`model_json_schema`). Zod는 `target`으로 draft-07, draft-04, openapi-3.0 등을 선택할 수 있다([스키마 자동 생성](#model-json-schema)).
- **선언 방법(일반 지식)**: 스키마 안의 `$schema` 키워드로 메타 스키마 URI를 적어 드래프트를 밝힌다. 이 선언 방법은 위 공식 페이지에서는 확인하지 못했다.
- **권장(제안)**: 새 스키마는 2020-12를 기본으로 하되, 쓰는 도구가 지원하는 드래프트를 먼저 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  D4["draft-04"] --> D6["draft-06"] --> D7["draft-07"] --> D19["2019-09"] --> D20["2020-12 (현재)"]
```
```mermaid
flowchart TD
  S["내 스키마"] --> Q{"대상 도구가 지원하는 드래프트?"}
  Q -- "2020-12" --> U["최신 키워드 사용 가능"]
  Q -- "draft-07 등" --> L["구버전 키워드만, 합성은 풀어 쓰기"]
```

## 예시
```python
# Pydantic: 2020-12 스키마
Model.model_json_schema()
```
```ts
// Zod: 대상 드래프트 선택
z.toJSONSchema(schema, { target: "draft-07" });
```
- 교육 소재: 표준이 시간에 따라 바뀌므로 "어느 버전인지"를 항상 명시하라는 협업 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 드래프트 | JSON Schema 사양의 버전 |
| OpenAPI 3.0/3.1 | API 명세 형식. 3.1은 2020-12와 호환(Pydantic 문서) |
| 메타 스키마 | 스키마를 검증하는 스키마 |

## 더 읽을거리
- [Specification (JSON Schema)](https://json-schema.org/specification) — 버전 목록과 2020-12 구조(직접 읽음).
- [Object](https://json-schema.org/understanding-json-schema/reference/object), [type](https://json-schema.org/understanding-json-schema/reference/type) — 키워드별 도입 시점(직접 읽음).
