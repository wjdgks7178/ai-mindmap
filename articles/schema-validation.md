# 스키마 검증

> LLM의 출력이 약속한 JSON 구조(필드 이름·타입·허용 값)에 맞는지 JSON 스키마로 기계적으로 확인하는 검사. 프롬프트 체인의 게이트로 가장 값싸고 확실하다.

## 쉽게 말하면
택배 송장에 "받는 사람, 주소, 전화번호" 칸이 모두 채워졌는지 스캐너가 먼저 확인하는 것과 같다. 내용이 맞는지는 모르더라도 칸이 비었거나 전화번호 칸에 글자가 들어 있으면 바로 되돌릴 수 있다.

## 자세히
(JSON Schema 공식 사이트와 OpenAI Structured Outputs 가이드, 직접 확인 2026-12.)
- **JSON Schema**: 다른 JSON 데이터의 구조를 설명하는 JSON 형식의 선언적 규격. 프로그램이 아니라 데이터다. 도구가 자동으로 기록이 스키마에 맞는지 검증한다. 공식 예: `{"type":"object","properties":{"first_name":{"type":"string"},"birthday":{"type":"string","format":"date"}, ...}}`. `address`를 단일 문자열로 주면 객체여야 하는 스키마를 통과하지 못한다.
- **한계(공식 문서)**: 스키마는 모든 규칙을 표현하지 못한다. 값들 사이의 관계처럼 임의 코드가 필요한 규칙은 **의미 검증**을 따로 코드로 해야 한다.
- **게이트에서의 쓰임**: 체인의 단계 출력 → 스키마 검증 → 통과하면 다음 단계, 실패하면 [재시도](#retry-budget) 또는 [빠른 실패](#fail-fast). 검증 오류 메시지를 다음 시도 프롬프트에 넣으면 복구율이 오른다(이 지도의 제안).
- **생성 단계에서 강제하는 방법: Structured Outputs(OpenAI)**: 모델의 비거절 응답이 제공한 JSON Schema를 따르도록 제약한다. 효과: 필수 필드·enum 값 강제, 거절을 프로그램으로 감지, 형식을 위한 강한 프롬프트가 덜 필요. `text.format`에 `json_schema`와 `strict: true`를 설정하고, SDK는 Pydantic·Zod 등으로 스키마를 정의해 타입이 있는 결과를 돌려준다. 새 스키마의 첫 요청은 지연이 추가된다. **JSON 모드**는 유효한 JSON만 보장하고 스키마 준수는 보장하지 않는다. 거절·미완료 응답(`max_output_tokens` 도달 등)은 파싱 전에 확인해야 한다. 지원 모델과 파라미터 이름은 바뀔 수 있으니 문서를 확인한다.
- **검증 3층(제안)**: ① 구문(JSON이 파싱되는가) ② **스키마**(필드·타입·enum·범위) ③ 의미·업무 규칙(합계가 맞는가, 날짜 순서). 앞 단계를 통과해야 다음 단계를 한다.
- **Python 예시(일반적 사용, 이번에 공식 문서로 확인하지는 않음)**:
```python
from jsonschema import validate, ValidationError
schema = {"type": "object", "required": ["category", "confidence"],
          "properties": {"category": {"enum": ["환불", "배송", "기타"]},
                         "confidence": {"type": "number", "minimum": 0, "maximum": 1}}}
try:
    validate(instance=llm_json, schema=schema)
except ValidationError as e:
    retry_with(error=e.message)
```

## 그림으로 보기
```mermaid
flowchart LR
  L["LLM 출력"] --> P{"JSON 파싱?"}
  P -->|"실패"| R["재시도"]
  P -->|"성공"| S{"스키마 통과?"}
  S -->|"실패"| R
  S -->|"성공"| M{"업무 규칙 통과?"}
  M -->|"성공"| N["다음 단계"]
  M -->|"실패"| R
```
```mermaid
flowchart TD
  X["JSON 모드"] --> X1["유효한 JSON만 보장"]
  Y["Structured Outputs·스키마 검증"] --> Y1["필드·타입·enum까지 보장"]
```

## 예시
문의 분류 단계가 `{"category": "환불", "confidence": 0.93}` 형태를 내야 한다. 모델이 `{"category": "refund?"}`를 내면 enum 위반·필수 필드(confidence) 누락으로 스키마 검증이 실패하고, 오류 메시지를 붙여 한 번 재시도한다(가상 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스키마 검증 | 형식·타입·허용 값 확인 |
| 의미 검증 | 값 사이의 업무 규칙 확인 |
| [LLM 게이트](#llm-gate) | 다른 모델이 내용 품질을 판정(비용↑) |
| JSON 모드 | 유효한 JSON만 보장 |

## 더 읽을거리
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/about) — JSON Schema의 정의와 예(직접 확인).
- [OpenAI Structured Outputs 가이드](https://developers.openai.com/api/docs/guides/structured-outputs) — 스키마 강제 출력과 JSON 모드 차이(직접 확인).
