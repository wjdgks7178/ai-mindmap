# 의미 검증 단계

> **의미 검증**은 JSON이 스키마의 **모양**(타입·필수 필드)을 지킨 뒤, 값이 **업무 규칙과 맞는지**(시작일<종료일, 합계=항목 합, 존재하는 ID 등) 따로 확인하는 단계다.

## 쉽게 말하면
신청서의 모든 칸이 채워지고 숫자 칸에 숫자가 들어갔다고(모양 검사) 끝이 아니다. 접수 담당자가 "생년월일이 미래일 수 있나?", "합계가 맞나?"를 한 번 더 보는 것이 의미 검증이다.

## 자세히
- **스키마가 못 잡는 것**: 필드 간 관계, 외부 데이터와의 대조(그 고객 ID가 DB에 있나), 계산 일치, 시간 순서, 권한 규칙. OpenAI 구조화 출력 문서도 스키마는 완결된 응답의 **형태**를 보장할 뿐이며 "스키마가 표현하지 않는 비즈니스 규칙은 직접 검증"해야 한다고 말한다.
- **Pydantic(파이썬) 예** (공식 문서 확인)
  - **필드 검증자** `@field_validator`: 필드 하나를 검사·변환. 기본은 타입 검증 **후**(after), `before`는 원본 입력 단계.
  - **모델 검증자** `@model_validator(mode='after')`: 모델 전체 인스턴스에서 **여러 필드를 비교**할 때 권장되는 방법. `self`를 반환해야 한다.
  - 필드 검증자에서 앞 필드를 보려면 `ValidationInfo.info.data`. 필드는 **정의 순서대로** 검증되므로 뒤에 정의된 필드는 아직 없다.
  - 위반은 `ValueError`로 던지면 `ValidationError`(메시지 `Value error, ...`)로 묶여 보고된다. `assert`는 `python -O`에서 건너뛰므로 피한다.
- **LLM 출력에서의 위치**: ① 구조화 출력/스키마로 모양 보장 → ② 의미 검증 → ③ 실패하면 오류 메시지를 모델에 돌려주고 재시도(검증-재시도 루프) 또는 사람 확인.
- 설계 팁: 규칙을 코드로 쓰고 실패 사유를 사람이 읽을 문장으로 남기면 재시도 프롬프트에 그대로 쓸 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  O["LLM 출력"] --> S["1 스키마 검증: 모양"]
  S -->|"통과"| M["2 의미 검증: 업무 규칙"]
  S -->|"실패"| RT["오류를 담아 재요청"]
  M -->|"통과"| U["사용·저장"]
  M -->|"실패"| RT
  RT --> O
```
```mermaid
flowchart TD
  V["모양은 맞는 출력"] --> C1["start_date < end_date ?"]
  V --> C2["합계 = 항목 합 ?"]
  V --> C3["customer_id가 DB에 존재?"]
```

## 예시
```python
from pydantic import BaseModel, model_validator
from datetime import date

class Trip(BaseModel):
    start: date
    end: date

    @model_validator(mode="after")
    def check_order(self):
        if self.end < self.start:
            raise ValueError("end는 start 이후여야 함")
        return self
```
- 계약서 추출 에이전트: 스키마는 통과했지만 "계약 종료일이 시작일보다 빠르다"면 사람 검토로 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스키마 검증 | 타입·필수·형식 같은 **모양** |
| 의미 검증 | 값들의 **관계·업무 규칙** |
| [형식 정확성 vs 내용 정확성](#format-vs-content-accuracy) | 같은 맥락: 값이 사실인지는 또 다른 문제 |
| [required와 additionalProperties](#required-additional-properties) | 스키마 단계의 키워드 |

## 더 읽을거리
- [Pydantic Validators](https://pydantic.dev/docs/validation/latest/concepts/validators/) — 필드·모델 검증자.
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) — 스키마 보장 범위와 refusal.
