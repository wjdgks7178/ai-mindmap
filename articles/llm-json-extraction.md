# LLM JSON 추출

> LLM에게 글에서 정해진 필드를 뽑아 JSON 스키마에 맞춘 구조화된 결과로 돌려받는 실무 패턴. 개체명 인식의 현대판 활용이다.

## 쉽게 말하면
이메일 한 통을 읽고 "이름, 이메일, 관심 플랜, 데모 요청 여부"를 양식 칸에 채워 넣게 하는 일이다. 양식(스키마)이 정해져 있으니 결과를 바로 프로그램이 읽을 수 있다.

## 자세히
(Anthropic 「Structured outputs」 문서 기준, 모델·기능은 빠르게 변하므로 현재 문서를 확인)
- **JSON outputs**: 요청에 스키마를 보내면(`output_config.format`, type `json_schema`) 응답 텍스트가 스키마에 맞는 유효한 JSON이 된다. 잘못된 JSON에 대한 재시도 처리를 줄인다.
- **엄격한 도구 사용**: 도구에 `strict: true`를 주면 도구 이름과 입력이 스키마로 검증된다. 둘은 독립적으로도 함께도 쓸 수 있다.
- **SDK 도우미**: Python은 Pydantic, TypeScript는 Zod 등. `client.messages.parse()` 같은 도우미는 스키마를 변환해 보내고 원래 제약을 로컬에서 다시 검사한다. 원시 스키마는 `minimum` 같은 미지원 제약을 검증하지 못하므로 직접 검증.
- **지원 스키마**: object·array·string·integer·number·boolean·null, enum, const, anyOf, allOf, $ref, required, 문자열 형식(date-time, email, uri, uuid 등), minItems는 0 또는 1. 객체는 additionalProperties: false 필수.
- **미지원**: 재귀 스키마, oneOf(anyOf 사용), not 등.
- **운영 고려**: 새 스키마의 첫 요청은 문법 컴파일로 지연이 있고 24시간 캐시, 스키마 구조 변경은 캐시 무효화, 형식 지시 프롬프트로 입력 토큰이 늘어난다.
- 추출 품질 평가는 [정밀도·재현율·F1](#precision-recall-f1)과 [범위 일치 평가](#span-exact-match)로. 개체 찾기 자체는 [개체명 인식](#named-entity-recognition).
- 주의: 형식이 맞는 것과 내용이 맞는 것은 다르다. 환각된 값도 형식은 유효할 수 있다([환각](#hallucination)).

## 그림으로 보기
```mermaid
flowchart LR
    T["이메일 본문"] --> L["LLM + JSON 스키마"] --> J["{name, email, plan, demo}"] --> A["시스템 입력"]
```

```mermaid
flowchart TB
    O["출력 JSON"] --> V1["형식 검증: 스키마"]
    O --> V2["내용 검증: 원문 대조·규칙"]
```

## 예시
- 고객 문의 메일에서 주문번호·요청 유형·긴급도를 뽑아 티켓 시스템에 입력.
- 교육: 같은 이메일 10건으로 추출 결과를 사람이 정리한 정답과 비교해 F1을 계산.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON 형식 보장 | 구조가 스키마에 맞음 |
| 내용 정확성 | 값이 원문과 일치하는지(별도 검증 필요) |
| [규칙 엔진](#rule-engine) | 추출된 값에 정책을 결정적으로 적용 |

## 더 읽을거리
- [Structured outputs (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 스키마 지원 범위·운영 고려.
