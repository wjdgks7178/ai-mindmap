# Pydantic 출력 모델

> 원하는 출력 구조를 **파이썬 클래스(Pydantic `BaseModel`)로 정의**하면, SDK가 그 스키마를 모델에 전달하고 응답을 검증해 **타입이 붙은 객체**로 돌려주는 방식. JSON 문자열을 직접 파싱할 필요가 없다.

## 쉽게 말하면
서식 양식을 먼저 만들어 두고 "이 칸에 맞춰 적어 주세요"라고 요청하면, 돌아온 서류를 사람이 읽을 필요 없이 기계가 칸별로 바로 읽는다. 양식(스키마)이 곧 코드의 타입이다.

## 자세히
(Anthropic 공식 Structured outputs 문서 기준, 모델명은 문서 예시)
- **사용**: `client.messages.parse(..., output_format=ContactInfo)`는 Pydantic 모델의 스키마를 전송하고 응답을 검증해 `response.parsed_output`에 타입 객체를 담는다. 문서 예시: `name: str`, `email: str`, `plan_interest: str`, `demo_requested: bool` 필드의 `ContactInfo`.
- **중첩**: 알려진 필드는 중첩 Pydantic 모델로 쓴다. 평범한 `dict`는 `properties`가 빈 객체로 전달되어 `{}`만 반환될 수 있다.
- **원본 JSON 스키마를 직접 쓰는 경우**: 파일·OpenAPI 스펙·런타임 코드에서 온 스키마는 `output_config={"format":{"type":"json_schema","schema":...}}`로 넘기고 텍스트 블록을 `json.loads`로 직접 파싱한다. `additionalProperties`는 반드시 `false`.
- **SDK 변환(헬퍼)**: 미지원 제약(`minimum`, `maxLength` 등)을 전송 스키마에서 빼 설명(description)에 옮기고, 모든 객체에 `additionalProperties: false`를 추가하며, 문자열 포맷을 지원 목록으로 거른다. 검증형 헬퍼는 **원래 스키마로 응답을 다시 검증**하므로 `minimum: 100` 같은 제약이 로컬에서 강제된다.
- **지원/미지원**: `enum`/`const`, `anyOf`, `$ref`, `date-time`·`email`·`uuid` 등 일반 포맷은 지원. 재귀 스키마, `oneOf`, `not`은 미지원. `minimum` 등은 API가 직접 강제하지 않는다(헬퍼가 로컬에서 강제).
- **비용·지연**: 새 스키마의 첫 요청은 문법 컴파일 때문에 느리고, 컴파일된 문법은 마지막 사용 후 24시간 캐시된다. 스키마 구조를 바꾸면 캐시가 무효화된다. 형식 설명용 시스템 프롬프트가 추가돼 입력 토큰이 늘어난다.
- 다른 SDK(OpenAI, Instructor 등)에도 비슷한 Pydantic 연동이 있다(일반 지식, 여기서는 확인 안 함).

## 그림으로 보기
```mermaid
flowchart LR
    C["Pydantic 클래스<br/>ContactInfo"] --> S["JSON 스키마로 변환"]
    S --> M["모델 호출<br/>문법으로 출력 제한"]
    M --> J["JSON 응답"]
    J --> V["원 스키마로 검증"]
    V --> O["parsed_output<br/>타입 있는 객체"]
```

## 예시
```python
from pydantic import BaseModel
class ContactInfo(BaseModel):
    name: str
    email: str
    plan_interest: str
    demo_requested: bool

r = client.messages.parse(model="…", max_tokens=1024,
    messages=[{"role":"user","content":"이 메일에서 정보를 추출해: …"}],
    output_format=ContactInfo)
print(r.parsed_output.email)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Pydantic 모델 | 코드 타입에서 스키마 자동 생성·검증 |
| 원본 JSON 스키마 | 직접 파싱 필요, 외부 스펙 재사용에 유리 |
| [추출 결과 검증](#extraction-validation-checks) | 스키마가 못 막는 내용 오류까지 점검 |
| [거절·잘림 처리](#extraction-refusal-handling) | 스키마 준수가 깨지는 예외 상황 |

## 더 읽을거리
- [Anthropic: Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — Pydantic·JSON 스키마·한계(열어서 읽음)
