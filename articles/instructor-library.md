# Instructor 라이브러리

> Pydantic 모델로 **LLM의 구조화 출력을 받고 검증·재시도까지 처리**해 주는 Python 라이브러리.

## 쉽게 말하면
LLM에게 주문서 양식을 주고, 틀리게 쓰면 돌려보내 다시 쓰게 하는 사무 보조 도구다.

## 자세히
(Instructor 문서 직접 확인.)
- `instructor.from_provider("openai/gpt-4o-mini")`처럼 제공자 클라이언트를 감싸 `response_model`로 Pydantic 모델을 지정한다(문서 예시 모델명 기준).
- 검증 실패 시 [reask](#reask-pattern), 오류 메시지는 [설계](#error-message-design)에 따라 모델에 전달.
- 코드 검증과 LLM 검증을 같은 Pydantic 프레임워크로 쓴다.
- 구조화 출력(제공자 기능)과 달리 라이브러리가 제공자별 방식을 추상화하는 계층이라는 일반 설명이 가능하다.

## 그림으로 보기
```mermaid
flowchart LR
  P["Pydantic 모델"] --> I["Instructor"]
  I --> L["LLM"]
  L --> V["검증"]
  V -->|실패| I
```

## 예시
```python
class Ticket(BaseModel):
    priority: str
ticket = client.create(response_model=Ticket, max_retries=2, messages=[...])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Instructor | 구조화·검증·재시도 라이브러리 |
| 제공자 구조화 출력 | API 레벨 스키마 강제 |

## 더 읽을거리
- [Instructor: Reasking and validation](https://python.useinstructor.com/concepts/reask_validation/) — 직접 읽음.
