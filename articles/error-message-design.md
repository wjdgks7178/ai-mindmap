# 오류 메시지 설계

> 검증 오류 메시지는 **모델이 읽고 스스로 고칠 수 있도록 무엇이 왜 틀렸고 어떤 값이 허용되는지** 구체적으로 써야 한다.

## 쉽게 말하면
"틀렸어요"보다 "우선순위는 low, medium, high 중 하나여야 해요"라고 알려 줘야 학생이 바로 고친다.

## 자세히
(Instructor 문서 직접 확인.)
- 명확한 메시지가 자가 수정을 돕는다. 코드 검증기는 **무엇이 틀렸는지 정확히** 쓴다.
- `llm_validator`는 실패 메시지를 LLM이 생성해 reask에 유용하다.
- 예: `raise ValueError("Priority must be one of: low, medium, high.")`.
- 토큰 절약: Pydantic이 오류마다 문서 URL을 붙이므로 `disable_pydantic_error_url()`(환경변수 `PYDANTIC_ERRORS_INCLUDE_URL=0`)로 제거할 수 있다.
- `context` 인자로 원문 같은 런타임 데이터를 검증기에 넘겨 "인용이 원문에 있나" 같은 검사를 한다.

## 그림으로 보기
```mermaid
flowchart LR
  E["오류 발생"] --> M["구체적 메시지: 무엇이·허용값"]
  M --> L["모델 자가 수정"]
```

## 예시
나쁜 메시지: "invalid". 좋은 메시지: "date는 YYYY-MM-DD 형식이어야 합니다. 받은 값: 12/10".

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구체적 메시지 | 수정 성공률 ↑ |
| 모호한 메시지 | 재시도 낭비 |

## 더 읽을거리
- [Instructor: Reasking and validation](https://python.useinstructor.com/concepts/reask_validation/) — 직접 읽음.
