# LLM과 규칙 검증 결합

> LLM이 만든 출력을 사람이 정한 규칙·스키마·원문 대조 코드로 검사하고, 통과한 것만 다음 단계로 보내는 실무 패턴. [뉴로-심볼릭 AI](#neuro-symbolic-ai)를 가장 가볍게 쓰는 방법이다.

## 쉽게 말하면
신입이 쓴 보고서를 검수자가 체크리스트로 확인하는 일이다. 형식이 틀리면 "이 부분이 틀렸다"고 적어 돌려보내고, 숫자가 원본과 다르면 반려하며, 원본에 없는 정보는 사람에게 넘긴다. 신입(LLM)은 빠르지만 가끔 틀리고, 체크리스트(규칙)는 느리지 않고 틀리지도 않는다.

## 자세히
검사는 두 층으로 나눈다.
- **모양 검사(shape)**: JSON이 깨지지 않았는지, 필드 타입이 맞는지. Pydantic 같은 스키마 라이브러리로 한다. strict 모드를 켜면 `"125000"`을 정수로 몰래 바꾸지 않고 실패시킨다. 스키마로 디코딩을 제한(constrained decoding)하면 깨진 출력은 거의 사라지지만, "금액이 인용 줄과 일치해야 한다" 같은 의미 규칙은 못 지킨다.
- **내용 검사(semantic)**: 출력이 원문과 맞는지 코드로 대조한다. 인용문이 원문에 실제로 있는지, 통화·식별자가 맞는지, 합계가 맞는지. 원문에 없는 사실은 nullable 필드로 비워 두게 해서 지어내지 않게 한다.

**재시도 정책** (MachineLearningMastery, 2026-11-12 글 기준 권장)
- 모양 오류만 다시 시도하고 총 3회까지.
- 실패 이유를 짧게 모델에 돌려준다. Instructor는 실패한 응답 뒤에 "Please correct the function call; errors encountered:" + 오류 내용을 붙여 다시 묻는다(`max_retries`).
- 원문과 모순되거나 거부(refusal)된 결과는 다시 뽑아도 원문이 안 바뀌므로 재시도하지 않는다.
- 결과를 accepted / needs_review(사람에게) / rejected(기록만) / shape_error로 나눠 accepted만 하류로 보낸다.

주의: 규칙 검증은 환각을 줄이지만 규칙이 못 보는 오류는 통과한다. 검증 규칙의 품질이 곧 신뢰도다. LLM이 LLM을 검사하는 방식(`llm_validator`)도 있으나, 그 판정은 결정적이지 않다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    P["프롬프트"] --> L["LLM 출력"]
    L --> S{"모양 검사"}
    S -->|"실패"| R["오류 메시지와 함께 재요청<br/>최대 3회"]
    R --> L
    S -->|"통과"| C{"원문 대조 규칙"}
    C -->|"일치"| A["accepted"]
    C -->|"정보 없음"| H["needs_review: 사람"]
    C -->|"모순"| X["rejected: 기록"]
```

```mermaid
sequenceDiagram
    participant App as 앱
    participant M as LLM
    App->>M: 송장에서 금액 추출
    M-->>App: 금액 "125000" 문자열
    App->>App: strict 검사 실패
    App->>M: amount는 정수여야 함
    M-->>App: 금액 125000
    App->>App: 원문 줄과 대조 통과
```

## 예시
```python
class UserDetails(BaseModel):
    name: str
    age: int
    @field_validator("name")
    @classmethod
    def upper(cls, v):
        if v.upper() != v: raise ValueError("Name must be uppercase")
        return v
client.create(response_model=UserDetails, max_retries=2, messages=[...])
```
- 업무: 송장·계약서에서 금액·기한을 추출한 뒤, 합계 재계산과 원문 인용 일치를 코드로 확인. 교육에서는 "검증 없음 / 검증+재시도" 두 버전의 오류율을 비교하는 실습이 좋다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 규칙 검증 결합 | 출력 뒤에 결정적 검사를 붙임 |
| [뉴로-심볼릭 AI](#neuro-symbolic-ai) | 신경망+기호 결합 전반. 이 패턴은 그중 실무형 |
| [RAG](#rag) | 입력에 근거 문서를 넣음. 검증은 출력 쪽 |
| [환각](#hallucination) | 문제 현상. 검증은 대응책 중 하나 |

## 더 읽을거리
- [Instructor: Reasking and validation](https://python.useinstructor.com/concepts/reask_validation/) — 검증 오류를 모델에 되돌려 재시도하는 방식.
- [Getting Reliable Structured Outputs from LLMs (MachineLearningMastery, 2026-11-12)](https://machinelearningmastery.com/getting-reliable-structured-outputs-from-llms-validation-retries-and-constrained-decoding/) — 재시도 정책·원문 대조.
