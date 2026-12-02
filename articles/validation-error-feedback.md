# 검증 오류를 프롬프트에 되먹임

> 모델 출력이 검증에서 떨어졌을 때, 실패한 답과 오류 메시지를 대화에 덧붙여 "이 부분을 고쳐 다시 내라"고 재요청하는 방식(reask). 같은 질문을 그냥 반복하는 것보다 복구 확률이 높다.

## 쉽게 말하면
작문 숙제를 돌려줄 때 "다시 써"라고만 하면 같은 실수를 반복하기 쉽다. 빨간 펜으로 "3번째 줄 날짜가 시작일보다 빠름"처럼 짚어 주면 고쳐 온다. 검증 오류 메시지가 빨간 펜이다.

## 자세히
(Instructor의 reask·retrying 문서 직접 확인 2026-12. Instructor는 Pydantic 기반 오픈소스 라이브러리다. 복구율을 높인다는 점은 라이브러리 설계 취지이며, 수치로 확인한 근거는 없다.)
- **동작**: `create(..., max_retries=2)`처럼 재시도 횟수를 주면, JSON 해석 실패나 검증 실패 때 실패한 응답과 오류를 설명하는 사용자 메시지를 대화에 붙여 모델에게 다시 맞추게 한다. 문서는 정확히 무엇이 덧붙는지 상세히 적지 않고 "실패한 시도가 reask 처리기로 전달돼 맥락 있는 오류 메시지와 점진적 수정이 가능하다"고만 한다.
- **오류 문구가 중요**: 모델이 행동할 수 있는 구체적 메시지일수록 좋다. LLM 검증기가 쓴 오류 설명도 재요청에 유용하다고 한다. Pydantic 오류 메시지에 붙는 문서 URL은 토큰만 쓰므로 `disable_pydantic_error_url()`로 끌 수 있다.
- **재시도 상한**: `max_retries`는 첫 시도에 더해 최대 그만큼 다시 시도한다. 이는 SDK 자체의 전송 오류 재시도(속도 제한·서버 오류)와 별개다. 모두 실패하면 `InstructorRetryException`이 발생하고 `n_attempts`, `failed_attempts`로 기록을 볼 수 있다.
- **사용자 정의 정책**: Tenacity의 `Retrying` 객체를 넘겨 검증 오류에만 재시도, 대기(지수 백오프), 시도 횟수 상한을 정할 수 있다.
- **비용 통제**: 재시도마다 호출이 늘어난다. `token_budget`은 누적 토큰이 한도에 닿으면 검증 재시도를 멈춘다(요청당 상한은 아님, 스트리밍 응답엔 사용 불가). `timeout`은 시도 사이에만 검사된다.
- **운영 팁(이 지도의 정리)**: ① 재시도는 2~3회로 제한 ② 끝내 실패하면 [사람 검토 큐](#human-review-queue)로 ③ 실패 사유 로그를 모아 프롬프트·스키마를 고친다 ④ 결정적 규칙([의미·업무 규칙 검증](#semantic-validation-rules))의 오류 메시지를 사람이 읽기 좋게 쓰면 모델에게도 좋다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 앱
  participant M as 모델
  A->>M: 요청
  M-->>A: 응답 1
  A->>A: 검증 실패: 종료일이 시작일보다 빠름
  A->>M: 이전 응답 + 오류 설명 + 고쳐 달라
  M-->>A: 수정된 응답 2
  A->>A: 검증 통과
```
```mermaid
flowchart TD
  F["검증 실패"] --> C{"재시도 횟수 남음?"}
  C -->|예| R["오류 되먹임 재요청"]
  C -->|아니오| X["예외·사람에게 이관"]
```

## 예시
송장 추출에서 `total`이 `amount + tax`와 다르다는 오류를 "합계가 부분 합과 맞지 않음. amount=100, tax=10, total=120"으로 구체적으로 알려 재요청하자 두 번째 시도에서 고쳐졌다(가상 사례). 두 번 모두 실패하면 사람 큐로 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검증 오류 되먹임 | 오류 내용을 넣어 재요청 |
| 단순 재시도 | 같은 요청 반복 |
| SDK 재시도 | 전송·속도 제한 오류 대응 |
| [Structured Outputs strict](#structured-outputs-strict) | 형식 오류 자체를 줄임, 규칙 위반 재요청은 별도 |

## 더 읽을거리
- [Reask validation (Instructor)](https://python.useinstructor.com/concepts/reask_validation/) — 검증 오류로 모델 자가 교정(직접 확인).
- [Retrying (Instructor)](https://python.useinstructor.com/concepts/retrying/) — max_retries·token_budget·실패 동작(직접 확인).
