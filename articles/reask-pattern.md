# reask 패턴

> LLM 출력이 검증에 실패하면 **오류 메시지를 대화에 붙여 모델에게 다시 고치게 하는** 재시도 방식. Instructor에서 `max_retries`로 쓴다.

## 쉽게 말하면
작문 숙제를 제출했는데 "이 문장은 주제와 맞지 않아요"라는 첨삭이 돌아오면 학생이 고쳐 다시 내는 것과 같다.

## 자세히
(Instructor 문서 직접 확인.)
- `create(..., max_retries=N)`: 검증 실패 시 모델의 응답과 **오류를 담은 사용자 메시지**를 추가해 재시도한다. Pydantic 검증 오류와 JSON 디코딩 오류 둘 다 포함.
- 검증은 코드 기반(`field_validator`, `AfterValidator`)과 LLM 기반(`llm_validator`를 `BeforeValidator`로 감쌈) 둘 다 가능.
- 비용: 재시도마다 토큰이 더 든다 → [재시도 토큰 예산](#retry-token-budget).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 앱
  participant M as LLM
  U->>M: 요청
  M-->>U: 출력
  U->>U: 검증 실패
  U->>M: 출력 + 오류 메시지로 재요청
  M-->>U: 수정된 출력
```

## 예시
```python
ticket = client.create(response_model=Ticket, max_retries=2, messages=[...])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| reask | 오류 피드백으로 재시도 |
| 단순 재시도 | 같은 요청 반복 |

## 더 읽을거리
- [Instructor: Reasking and validation](https://python.useinstructor.com/concepts/reask_validation/) — 직접 읽음.
