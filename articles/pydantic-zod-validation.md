# Pydantic·Zod 검증

> 파이썬의 Pydantic과 자바스크립트·타입스크립트의 Zod는 데이터의 타입·범위·형식을 선언해 두고 실제 데이터가 맞는지 검사하는 검증 라이브러리다. LLM의 구조화 출력이나 도구 인자를 받은 직후 "내 코드가 믿고 써도 되는 값인가"를 확인하는 데 쓴다.

## 쉽게 말하면
공항 입국 심사대의 서류 양식이다. 양식(스키마)에 "나이는 숫자, 1~9명"처럼 적혀 있고, 모델이 가져온 서류가 양식에 맞는지 심사관(검증기)이 확인한다. 안 맞으면 어떤 칸이 왜 틀렸는지 알려 준다.

## 자세히
(출처: 이 세션에서 Pydantic 2.13.5를 직접 실행한 결과. Pydantic 공식 문서는 리디렉션으로 이번에 열지 못했고, Zod는 이 세션에서 열어 확인하지 않아 아래 Zod 내용은 일반적 설명에 한정한다. 2026-12-04.)
- **Pydantic(직접 실행)**: 모델 클래스에 타입과 제약(`Field(ge=1, le=9)`)을 선언한다. 입력 `{'passengers': '2'}`는 기본(lax) 모드에서 문자열 `'2'`를 정수 `2`로 **변환**해 통과, `'two'`는 `int_parsing` 오류, `12`는 `less_than_equal` 오류. 오류 객체는 어느 필드(`loc`)가 왜(`type`) 틀렸는지 알려 준다.
- **엄격 모드(직접 실행)**: `model_validate({'passengers':'2'}, strict=True)`는 문자열 `'2'`를 변환하지 않고 거부한다(오류). 에이전트 도구 인자처럼 "타입을 정확히" 요구할 때 유용하다.
- **JSON 직접 검증과 스키마 생성(직접 실행)**: `model_validate_json('{"passengers": 2}')`로 JSON 문자열을 바로 검증하고, `model_json_schema()`로 JSON Schema를 생성해 도구 정의의 `input_schema`로 재사용할 수 있다(이중 정의 방지).
- **Zod(일반 설명, 이번에 확인 못 함)**: 타입스크립트 쪽 스키마 선언·검증 라이브러리로 파싱 결과 타입을 추론해 준다. 정확한 API는 공식 문서를 확인한다.
- **어디에 끼우나(제안)**: 모델 출력·도구 인자·외부 API 응답이 코드로 들어오는 지점마다 검증 → 실패하면 오류 내용을 모델에 돌려줘 재시도시킨다([도구 오류 메시지 설계](#tool-error-messages)). 생성 단계에서 스키마를 강제하는 [strict tool use](#strict-tool-use-flag)와 함께 쓰면 형식은 이중으로 방어된다.
- **한계**: 스키마가 표현하지 못하는 업무 규칙(존재하는 ID인가, 예약 가능한 날짜인가)은 별도 검증이 필요하다([서버 측 검증](#server-side-validation)). lax 모드의 자동 변환이 의도치 않은 값을 통과시킬 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
  M["모델 출력·도구 인자(JSON)"] --> V["Pydantic / Zod 스키마 검증"]
  V -->|"통과"| C["타입이 보장된 객체로 사용"]
  V -->|"실패"| E["오류(필드·사유) → 모델에 반환해 재시도"]
```
```mermaid
flowchart LR
  S["Pydantic 모델 한 번 정의"] --> J["model_json_schema → 도구 input_schema"]
  S --> V["model_validate → 인자 검증"]
```

## 예시
```python
from pydantic import BaseModel, Field, ValidationError
class Booking(BaseModel):
    destination: str
    passengers: int = Field(ge=1, le=9)

Booking(destination="Tokyo", passengers="2")   # lax: 2로 변환
Booking.model_validate({"destination":"Tokyo","passengers":"2"}, strict=True)  # 오류
```
(위 동작은 Pydantic 2.13.5에서 직접 확인.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Pydantic·Zod 검증 | 받은 뒤 코드에서 검증 |
| [strict tool use](#strict-tool-use-flag) | 모델 생성 단계에서 형식 강제 |
| [서버 측 검증](#server-side-validation) | 업무 규칙까지 포함한 검증 |
| [파싱 전 stop_reason 확인](#stop-reason-before-parse) | 검증 이전의 응답 상태 확인 |

## 더 읽을거리
- [Pydantic Docs](https://docs.pydantic.dev/latest/) — 모델·검증·JSON Schema(이번에는 열지 못함, 동작은 직접 실행으로 확인).
- [Strict tool use (Claude API Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) — 생성 단계 스키마 강제(열어서 확인).
