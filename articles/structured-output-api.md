# 구조화 출력

> 모델의 답을 **지정한 JSON 스키마에 맞는 형태로 받도록** API가 지원하는 기능. 후처리 코드가 깨질 걱정을 크게 줄여 준다.

## 쉽게 말하면
자유 서술형 답안지 대신 칸이 정해진 서식에 답을 적게 하는 것이다. 이름 칸에 숫자를 적거나 필수 칸을 비우는 실수가 줄어든다.

## 자세히
검색으로 확인한 Claude·OpenAI 문서 요약이다(전체 본문을 직접 열어 보지는 못했고, 지원 범위·제한은 각 최신 문서 확인 필요).
- **Claude**: 두 방식이 있다. ① **JSON 출력** — 스키마를 `output_config.format`에 `type: "json_schema"`로 지정(예전 `output_format` 필드는 Bedrock 문서에서 폐지 표기). ② **엄격한 도구 사용** — 도구 정의에 `strict: true`를 두면 도구 이름·입력이 `input_schema`에 맞도록 보장. 두 기능은 독립적으로, 또는 함께 쓸 수 있다. 지원되는 JSON Schema 기능에는 제한이 있다.
- **OpenAI**: JSON 모드(`response_format: {"type":"json_object"}`)는 **문법적으로 유효한 JSON**만 보장한다. **Structured Outputs**(`type:"json_schema"` + `strict:true`)는 필수 필드·타입·enum까지 강제. 엄격 모드는 JSON Schema의 일부만 허용하고 모든 객체에 `additionalProperties: false`, 모든 속성을 `required`에 넣어야 한다고 알려져 있다(2차 자료 기준). 지원하지 않는 기능은 오류.
- **주의**: 포럼에는 엄격 모드에서 스키마가 지켜지지 않았다는 보고도 있으므로 운영에서는 [JSON 스키마 검증](#json-schema-validation)을 병행한다.
- **형식 보장 ≠ 내용 정확성**: 스키마에 맞는 JSON이어도 값이 틀릴 수 있다(환각).

## 그림으로 보기
```mermaid
flowchart LR
  S["JSON 스키마"] --> M["모델 생성(제약)"]
  M --> O["스키마에 맞는 JSON"]
  O --> V["검증·사용"]
```
```mermaid
flowchart TD
  J1["프롬프트로 JSON 요청"] --> R1["형식 어긋날 수 있음"]
  J2["JSON 모드"] --> R2["유효한 JSON, 스키마 보장 없음"]
  J3["구조화 출력(strict)"] --> R3["스키마 준수 강제"]
```

## 예시
- 고객 문의를 `{"category": "환불|배송|기타", "urgency": 1-5}` 형태로 분류해 시스템에 바로 넣기.
- 에이전트 도구에 `strict: true`를 두어 잘못된 인자 호출을 줄이기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구조화 출력 | 스키마 준수 강제 |
| JSON 모드 | 유효한 JSON만 |
| 프롬프트 요청 | 모델이 따르길 기대 |
| [JSON 형식](#json-format) | 상위 노드 |

## 더 읽을거리
- [Structured outputs (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 방식과 제한.
- [Introducing Structured Outputs in the API (OpenAI)](https://openai.com/index/introducing-structured-outputs-in-the-api/) — 소개.
