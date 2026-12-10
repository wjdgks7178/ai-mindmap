# 구조화 출력 추출

> 문서·이미지·이메일 같은 비정형 입력에서 **정해 둔 JSON 스키마에 맞는 필드(이름, 금액, 날짜 등)만 뽑아내는 작업**이다. 모델 API의 구조화 출력(structured outputs) 기능을 쓰면 형식이 항상 유효한 JSON으로 보장된다.

## 쉽게 말하면
자유롭게 쓴 메모를 "이름 / 이메일 / 관심 요금제 / 데모 요청 여부"라는 빈칸 양식에 옮겨 적는 일이다. 양식(스키마)이 정해져 있으면 사람이 아닌 프로그램도 결과를 바로 읽을 수 있다.

## 자세히
(Anthropic "Structured outputs" 문서 직접 확인, 2026-12-10.)
- 보장 방식: **제약 디코딩(constrained decoding)**. 스키마를 벗어나는 토큰을 생성하지 못하게 해서 ① JSON 구문 오류 없음 ② 필수 필드·타입 보장 ③ 스키마 위반 재시도 불필요.
- 요청 방법: JSON 스키마를 `output_config.format`에 `type: "json_schema"`로 넘긴다. Python SDK는 Pydantic 모델을 `client.messages.parse(..., output_format=ContactInfo)`에 주면 변환·검증·파싱(`parsed_output`)까지 해 준다. 도구 입력은 `strict: true`로 보장한다(별도 기능, 함께 사용 가능).
- SDK 변환: 지원하지 않는 제약(`minimum`, `maxLength` 등)은 스키마에서 빼고 필드 설명에 덧붙이며, 모든 객체에 `additionalProperties: false`를 붙인다. 응답 검증을 하는 헬퍼는 **원래 제약을 코드에서 다시 검사**한다.
- 문서 팁: 키를 아는 필드는 `dict`가 아니라 **중첩 Pydantic 모델**로 정의한다. dict는 빈 `properties`로 전달돼 `{}`만 반환될 수 있다.
- **형식 보장 ≠ 내용 정확성.** 스키마를 지켜도 값이 틀릴 수 있으니 합계 검산·원문 대조 같은 검증은 별도로 한다(일반 원칙).
- 예외: 안전상 거절이면 `stop_reason: "refusal"`(200 응답, 토큰 과금)이고 출력이 스키마와 안 맞을 수 있다. `max_tokens`에 걸려 잘려도 마찬가지이므로 한도를 넉넉히 준다. 추론 과정을 요구하는 필드는 `reasoning_extraction` 거절을 부를 수 있어 짧은 설명 필드로 대신한다.
- 문서 예시 용도: 이미지·텍스트에서 데이터 추출, 인보이스 추출, 분류(카테고리·신뢰도·태그·감성).

## 그림으로 보기
```mermaid
flowchart LR
  A["비정형 입력<br/>PDF·이메일·이미지"] --> B["모델 + JSON 스키마"]
  B --> C["제약 디코딩"]
  C --> D["유효한 JSON"]
  D --> E["검증·후처리"]
  E --> F["DB·업무 시스템"]
```
```mermaid
flowchart TD
  R["응답 stop_reason"] --> O["end_turn: 스키마 준수"]
  R --> X["refusal: 스키마 불일치 가능"]
  R --> M["max_tokens: 잘림, 재요청"]
```

## 예시
```python
class Invoice(BaseModel):
    vendor: str
    total: float
    items: list[str]
resp = client.messages.parse(model="claude-opus-5-5", max_tokens=4096,
    output_format=Invoice, messages=[{"role":"user","content":f"인보이스에서 추출: {text}"}])
print(resp.parsed_output)
```
영수증 스캔 → 텍스트 → 위 코드 → 총액을 장부와 대조 검증.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구조화 출력 | 응답 전체를 스키마에 맞춤 |
| [엄격한 도구 사용](#structured-outputs-strict) | 도구 이름·입력을 스키마로 보장 |
| [JSON 스키마](#json-schema) | 구조를 기술하는 표준 언어 |
| [OCR](#ocr-doc-ai) | 이미지를 글자로, 추출은 그 이후 단계 |

## 더 읽을거리
- [Structured outputs (Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/structured-outputs) — 보장 방식·SDK 변환·예외 처리, 직접 읽음.
