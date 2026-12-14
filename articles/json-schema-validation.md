# JSON 스키마 검증

> JSON Schema는 **JSON 데이터의 모양(필드·타입)을 JSON으로 설명**하는 형식이다. 데이터가 스키마에 맞는지 검증해, 앱이 쓰기 전에 잘못된 입력을 걸러 낸다.

## 쉽게 말하면
서식 양식의 "성명란은 글자, 생년월일란은 날짜"라는 안내와 같다. 양식에 맞지 않으면 접수 창구에서 돌려보낸다.

## 자세히
json-schema.org 소개를 확인했다.
- JSON Schema는 "다른 데이터의 구조를 서술하는" 선언적 형식으로, 어떤 필드가 있어야 하고 값이 어떻게 표현되는지 정한다.
- 핵심 키워드: `type`(object, string 등), `properties`(객체 필드별 스키마, 중첩 가능), `format`(예: `date`). 문서의 예시: 생일이 "February 22, 1732"이고 주소가 문자열 하나인 레코드는 **실패**, 이름 필드가 분리되고 생일이 "1732-02-22", 주소가 구조화된 레코드는 **통과**.
- (`required`·`additionalProperties`는 이 페이지에 없어 일반 지식으로 언급: 필수 필드 지정, 정의 외 필드 허용 여부 제어.)
- 한계: 스키마는 **표면 구조**는 잘 표현하지만 모든 데이터 간 관계를 표현하지는 못한다. 복잡한 경우엔 범용 프로그래밍 언어로 **의미 검증 단계**를 추가한다.
- AI 활용: LLM 출력이 약속한 JSON 형식인지 검증할 때 쓰고, 실패하면 오류를 모델에 알려 재시도시킨다. 도구 호출 정의의 `input_schema`도 JSON Schema다.

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터(JSON)"] --> V["스키마 검증기"]
  S["스키마"] --> V
  V -->|"통과"| A["앱 처리"]
  V -->|"실패"| E["오류 메시지·재시도"]
```
```mermaid
flowchart TD
  O["LLM 출력"] --> P["JSON 파싱"]
  P --> V2["스키마 검증"]
  V2 -->|"실패"| F["오류를 모델에 전달해 재생성"]
```

## 예시
```json
{"type":"object","properties":{
  "name":{"type":"string"},
  "birthday":{"type":"string","format":"date"}}}
```
- 위 스키마에 `{"name":"Ana","birthday":"2000-01-02"}`는 통과, `{"name":3}`은 실패.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON 스키마 | 구조 규칙 서술 |
| 파싱 | 문자열이 JSON 문법인지 확인 |
| [구조화 출력](#structured-output-api) | 모델이 스키마에 맞게 생성하도록 하는 기능 |
| [JSON 형식](#json-format) | 상위 노드 |

## 더 읽을거리
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/about) — 소개와 예시.
