# format 주석 vs 검증

> JSON Schema의 `format`(예: `email`, `date-time`, `uuid`)은 **기본적으로 "주석(annotation)"일 뿐 검증에 영향을 주지 않는다.** 검증기가 설정으로 켜 줄 때만 형식 위반이 실패가 된다. 스키마에 `format: "email"`을 썼다고 이메일이 보장되지 않는다.

## 쉽게 말하면
서식 칸 옆에 "이메일 주소를 적으세요"라고 안내 문구(주석)만 적혀 있으면, 사람이 아무 글자나 적어도 접수된다. 접수 창구가 "정말 이메일 형식인지 확인합니다"라는 검사 기능을 **따로 켜야** 걸러진다.

## 자세히
(JSON Schema 공식 문서의 `format` 설명을 2026-12-14에 읽었다.)
- **기본 동작(문서)**: "기본적으로 `format`은 주석일 뿐 검증에 영향을 주지 않는다." JSON Schema로 쉽게 표현하기 어려운 의미(문자열이 날짜인지 등)를 덧붙이는 키워드다.
- **검증으로 쓰기(문서)**: 검증기가 **설정 옵션**을 제공할 수 있고, 켜면 해당 형식으로 해석되지 않는 값은 검증에 실패한다.
- **구현은 선택(문서)**: 검증기는 일부 내장 형식만 지원하거나 부분적으로만 검증할 수 있다(예: `@`가 있으면 이메일로 인정). **모르는 format은 무시**한다. 당사자들이 정의를 공유하면 **사용자 정의 format**도 가능하다.
- **내장 형식(문서)**: 날짜·시간 `date-time`, `time`(draft 7), `date`(draft 7), `duration`(2019-09) / 이메일 `email`, `idn-email`(draft 7) / 호스트 `hostname`, `idn-hostname`(draft 7) / IP `ipv4`, `ipv6` / 식별자 `uuid`(2019-09), `uri`, `uri-reference`(draft 6), `iri`·`iri-reference`(draft 7) / `uri-template`(draft 6) / `json-pointer`(draft 6), `relative-json-pointer`(draft 7) / `regex`(draft 7).
- **함정(해석)**
  1. 검증기 기본값으로 format이 검증되지 않아 **잘못된 날짜가 통과**한다.
  2. 검증기마다 지원 형식과 엄격도가 달라 **환경별로 결과가 다르다**.
  3. LLM 구조화 출력 API가 `format`을 무시하거나 일부만 지원하면, 모델이 형식에 맞는 값을 낸다는 보장이 없다. 응답 후 **애플리케이션에서 다시 검증**한다(Pydantic의 `EmailStr`, `datetime`, Zod의 `z.email()` 등으로).
- **대응**: 중요한 형식은 `pattern`(정규식)이나 언어 라이브러리 검증을 병행한다.

## 그림으로 보기
```mermaid
flowchart TD
  S["스키마: format: email"] --> V{"검증기 format 검증 켜짐?"}
  V -- "아니오 (기본)" --> A["주석만: 아무 문자열이나 통과"]
  V -- "예" --> B["이메일 형식 아니면 실패"]
```
```mermaid
flowchart LR
  F["format 값"] --> K{"검증기가 아는 형식?"}
  K -- "예" --> C["(켜졌다면) 검사"]
  K -- "아니오" --> I["무시"]
```

## 예시
```json
{ "type": "string", "format": "email" }
```
```python
# jsonschema 라이브러리 예(개념): 기본은 format을 검사하지 않고, format_checker를 줘야 검사
from jsonschema import Draft202012Validator, FormatChecker
v = Draft202012Validator(schema, format_checker=FormatChecker())
```
- 업무: AI가 만든 폼 검증 코드에서 `format: "email"`만 믿고 서버 검증을 생략한 곳을 찾아 보강한다.
- 교육 소재: "안내 문구와 실제 검사는 다르다"는 데이터 검증 원리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 주석(annotation) | 의미 정보만 덧붙임. 통과·실패에 영향 없음 |
| 검증(assertion) | 위반 시 실패 |
| `pattern` | 정규식으로 항상 검증 |
| `type` | 기본 타입 검증 |

## 더 읽을거리
- [type — format (JSON Schema 문서)](https://json-schema.org/understanding-json-schema/reference/type#format) — 주석과 검증, 내장 형식 목록(직접 읽음).
