# 추출 결과 검증

> 구조화 출력은 **형태**(필드·타입)를 맞춰 주지만 **내용**이 맞는지는 보장하지 못한다. 합계 대조, 필수값, 범위·교차 필드 검사 같은 규칙으로 값의 오류를 코드에서 잡는 단계.

## 쉽게 말하면
영수증을 스캔해 표에 옮겨 적는 직원이 칸은 다 채웠어도 "품목 합계와 총액이 안 맞네?" 하고 계산기를 두드려 보는 일이다. 서식 검사는 칸이 비었는지만 보고, 검산은 숫자가 말이 되는지 본다.

## 자세히
- **형태 vs 내용**: 스키마·Pydantic 변환은 타입과 필수 필드를 보장한다(Anthropic Structured outputs 문서는 일부 제약을 API가 아닌 SDK 헬퍼가 로컬에서 강제한다고 설명). 하지만 금액이 맞는지, 날짜가 말이 되는지는 별개다.
- **Pydantic 검증기(공식 문서 예시)**:
  - `@field_validator('price')`로 단일 필드 규칙(예: 가격은 양수).
  - 다른 필드와 비교하려면 `ValidationInfo`의 `info.data`를 읽는다. 다만 필드는 정의 순서대로 검증되므로 앞선 필드만 보인다.
  - 여러 필드를 함께 보는 규칙은 `@model_validator(mode='after')`가 낫다. 문서 예: `items`의 합이 `total`과 같아야 한다 — 다르면 `ValueError`, `ValidationError`로 전달.
  - `ValidationError`는 `error_count()`, `errors()[0]['msg']`로 읽는다.
- **추가로 둘 검사**: 필수값 누락(빈 문자열 포함), 허용 범위(날짜 과거/미래), 형식(이메일·전화번호 정규식), 합계·세금 대조, 원문에 실제 존재하는지(근거 문장 인용·검색), 중복 레코드.
- **실패 시 처리**: 검증 오류 메시지를 모델에 되돌려 **한 번 재시도**(자기 수정)하고, 그래도 실패하면 사람 검토 큐로 보낸다. 재시도는 횟수를 제한한다.
- **신뢰도**: LLM이 낸 자기 확신 수치는 참고만 하고, 규칙 기반 검증 통과 여부를 우선한다(일반 권고).
- 범위: 어떤 검증 규칙이 얼마나 오류를 잡는지는 자기 데이터로 평가해야 한다([성공 기준](#success-criteria-before-prompting)).

## 그림으로 보기
```mermaid
flowchart LR
    X["문서"] --> M["LLM 추출<br/>스키마 형태 보장"]
    M --> V{"내용 검증<br/>합계·범위·필수값"}
    V -->|통과| S["저장"]
    V -->|실패| R["오류 메시지로 1회 재시도"]
    R --> V2{"재검증"}
    V2 -->|통과| S
    V2 -->|실패| H["사람 검토"]
```

## 예시
```python
class Order(BaseModel):
    items: list[int]
    total: int
    @model_validator(mode='after')
    def check_sum_equals_total(self):
        if sum(self.items) != self.total:
            raise ValueError("합계 불일치")
        return self
```
청구서 추출에서 품목 합계가 총액과 다르면 자동으로 걸러 담당자에게 넘긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스키마 준수 | 필드·타입이 맞음 |
| 내용 검증 | 값이 말이 되는지 규칙으로 확인 |
| [Pydantic 출력 모델](#pydantic-output-model) | 검증기를 붙일 수 있는 틀 |
| [거절·잘림 처리](#extraction-refusal-handling) | 응답 자체가 비정상인 경우 |

## 더 읽을거리
- [Pydantic: Validators](https://pydantic.dev/docs/validation/latest/concepts/validators/) — field/model validator 예시(열어서 읽음)
- [Anthropic: Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 보장 범위와 한계
