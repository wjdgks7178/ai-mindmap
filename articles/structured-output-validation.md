# 구조화 출력 검증

> 모델 출력이 **약속한 JSON 구조와 값 규칙을 지켰는지 코드가 확인**하는 단계다. API의 구조화 출력 기능이 "모양"을 보장해 주더라도, 값이 **맞는지(업무 규칙)** 는 여전히 내가 검증해야 한다.

## 쉽게 말하면
서류 양식 칸이 정확히 채워졌는지(모양)와, 적힌 금액이 실제 영수증과 맞는지(내용)는 다른 검사다. 양식 검사는 기계가 해 주지만, 내용 검사는 담당자가 해야 한다.

## 자세히
(출처: Claude API 문서 "Structured outputs"를 열어 확인, 2026-12-03. 문서 마지막 구간은 읽지 못했다. 모델·기능 목록은 자주 바뀐다.)
- **두 기능**: **JSON outputs**(`output_config.format`에 `type: "json_schema"`)는 응답을 스키마에 맞게 제한하고, **strict tool use**(도구에 `strict: true`)는 도구 이름·입력을 스키마로 검증한다. 한 요청에서 함께 쓸 수 있다.
- **보장 범위**: 제약 디코딩(constrained decoding)을 써서 응답이 **항상 유효한 JSON이고 스키마와 일치**하며 필드 타입이 보장되고 스키마 위반 재시도가 필요 없다고 문서는 설명한다. 응답은 텍스트 블록에 들어온다.
- **스키마 제한**: 재귀 스키마, `oneOf`(→`anyOf`), `not`, 외부 `$ref`, 숫자 제약(`minimum`·`maximum`·`multipleOf`), 문자열 길이 제약, 큰 `minItems` 등은 **지원되지 않고**, 객체에는 `additionalProperties: false`가 필요하다. 지원하지 않는 기능을 쓰면 400 오류.
- **그래도 검증이 필요한 경우**
  1. **API가 강제하지 않는 제약**: 위 지원 안 되는 제약은 API가 지켜 주지 않는다. SDK 도우미(Zod 등)는 이를 설명으로 옮기고 **로컬에서 검증**한다. 원본 스키마 도우미(`transform: false`)는 검증하지 않아 `minimum` 위반이 통과할 수 있다.
  2. **업무 규칙·의미 정확성**: 보장은 모양과 타입이지 값이 사실인지가 아니다(예: 금액 합계, 날짜 순서, 존재하는 ID).
  3. **잘림·거부(일반 주의)**: 문서 해당 구간은 확인하지 못했지만, `stop_reason`을 파싱 전에 확인하는 것이 안전하다(`max_tokens`로 잘린 응답은 완전한 JSON이 아닐 수 있고 거부 응답은 스키마와 다를 수 있음).
- **운영 팁**: 새 스키마의 첫 요청은 문법 컴파일 때문에 지연이 있고 컴파일 결과는 사용 후 24시간 캐시된다(구조를 바꾸면 무효화, 이름·설명만 바꾸면 유지). Pydantic 모델이면 `client.messages.parse(output_format=Model)`로 파싱·검증을 함께 한다.
- **검증 계층(제안)**: ① 스키마(API) ② 타입·범위(Pydantic/Zod) ③ 업무 규칙(코드) ④ 의미(LLM 심판·사람 샘플링).

## 그림으로 보기
```mermaid
flowchart TD
  M["모델 응답 JSON"] --> S{"스키마 일치?<br/>API 보장"}
  S --> T{"타입·범위 검증<br/>Pydantic·Zod"}
  T --> B{"업무 규칙 검증<br/>합계·날짜·ID 존재"}
  B -->|"통과"| OK["사용"]
  B -->|"실패"| R["재시도 또는 사람 검토"]
```
```mermaid
flowchart LR
  G["API 보장: 모양·타입"] --- X["내가 검증: 값이 맞는가"]
```

## 예시
```python
class Invoice(BaseModel):
    total: float
    items: list[Item]
resp = client.messages.parse(model="claude-sonnet-5-5", output_format=Invoice, ...)
inv = resp.parsed_output
assert abs(sum(i.price for i in inv.items) - inv.total) < 0.01   # 업무 규칙 검증
```
(모델 이름과 API는 문서에서 현재 값을 확인.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구조화 출력(API) | 모양·타입 보장 |
| 구조화 출력 검증 | 값·업무 규칙 확인까지 포함 |
| strict tool use | 도구 호출 인자를 스키마로 검증 |
| JSON 모드(구식) | 유효 JSON만 유도, 스키마 보장은 약함 |
| [출력 형식 명세](#output-format-spec) | 프롬프트에서 형식을 요청 |

## 더 읽을거리
- [Claude API — Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — JSON outputs·strict tool use·스키마 제한·검증 범위(열어서 확인, 끝부분 미열람).
