# LLM 검증기

> LLM 검증기는 **코드로 확정하기 어려운 규칙**("불쾌한 표현이 없는가", "답이 질문과 관련 있는가")을 **다른 LLM 호출로 검사**하는 검증 단계다. 규칙을 자연어로 쓸 수 있는 대신 호출 비용과 판정 흔들림이 따른다.

## 쉽게 말하면
철자나 합계는 계산기로 맞는지 알 수 있지만 "이 편지가 무례한가"는 사람이 읽어 봐야 한다. 그 "읽어 보는 사람" 역할을 또 다른 LLM에게 시키는 것이 LLM 검증기다.

## 자세히
(Instructor 문서 "Reask validation"을 직접 읽었다. 문서 기준이며 라이브러리 버전에 따라 API는 바뀔 수 있다.)
- **문서가 보여 주는 형태**: Pydantic 필드에 `BeforeValidator(llm_validator("don't say objectionable things", client=client))`를 붙인다. 모델이 낸 값이 규칙을 어기면 Pydantic이 **LLM이 만든 메시지로** 검증 오류를 낸다.
- **재시도와 결합(문서)**: 실패하면 `max_retries` 범위에서 실패한 응답과 "Please correct the function call; errors encountered:" + 오류 텍스트가 붙어 다시 요청된다. 문서는 "오류 메시지가 코드가 아니라 LLM이 만든 것이라 재요청에 도움이 된다"고 설명한다.
- **언제 쓰나(일반 원칙)**: ① 규칙을 코드로 표현하기 어렵다 ② 틀려도 비용이 작거나 사람 검토 단계가 뒤에 있다 ③ 규칙 수가 적다. 합계·날짜·형식처럼 **확정적 규칙은 코드**([교차 필드 검증](#cross-field-validation))가 낫다. 싸고 빠르고 재현 가능하기 때문이다.
- **비용(문서 + 추론)**: 문서는 비용 수치를 주지 않는다. 검증마다 **모델 호출이 추가**되고 재시도 시 입력이 누적되므로 비용이 늘어난다는 것은 문서 밖의 추론이다([재시도 토큰 예산](#retry-token-budget)).
- **신뢰도(일반 원칙)**: LLM 검증기도 판정자라서 편향(위치·자기 선호)과 흔들림이 있다. 사람 표본과 대조해 정확도를 재고, 같은 입력에서 판정이 얼마나 일관된지 본다([판정자 검증](#llm-judge-validation)). 안전·법률 같은 중대 규칙의 **유일한 방어선으로 쓰지 않는다.**
- **설계 팁(일반 원칙)**: 규칙을 한 문장으로 구체적으로 쓰고("개인 전화번호를 포함하지 않는다"), 가능하면 예/아니오로 답하게 하며, 불확실하면 통과가 아니라 사람 검토로 보낸다.

## 그림으로 보기
```mermaid
flowchart LR
  O["모델 출력"] --> C{"코드로 확정 가능한 규칙?"}
  C -- 예 --> K["코드 검증"]
  C -- 아니오 --> L["LLM 검증기"]
  K --> R["통과/오류"]
  L --> R
```
```mermaid
flowchart TD
  L["LLM 검증기"] --> P["장점: 자연어 규칙·유연"]
  L --> N["단점: 추가 호출·흔들림·편향"]
```

## 예시
```python
from pydantic import BaseModel, BeforeValidator
from instructor import llm_validator
class Reply(BaseModel):
    text: Annotated[str, BeforeValidator(
        llm_validator("개인 전화번호를 포함하지 않는다", client=client))]
```
- 고객 응답 초안에서 규칙을 어기면 오류와 함께 재작성을 요청하고, 2회 실패하면 사람에게 넘긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 코드 검증 | 확정적·싸고 재현 가능 |
| LLM 검증기 | 유연하지만 호출 비용·흔들림 |
| [체크리스트형 판정](#checklist-style-judging) | 평가용 판정 틀(검증과 비슷하게 예/아니오 분해) |
| [LLM 게이트](#llm-gate) | LLM 판정으로 흐름을 분기 |

## 더 읽을거리
- [Reask validation — Instructor 문서](https://python.useinstructor.com/concepts/reask_validation/) — llm_validator와 재시도(직접 읽음)
