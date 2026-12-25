# 종료 후 스키마 검증

> 응답이 정상 종료됐어도, 구조화 출력을 쓰는 앱은 내용이 약속한 스키마와 맞는지 한 번 더 검증하고, 안 맞으면 폐기·재시도하는 단계.

## 쉽게 말하면
택배가 "배송 완료"로 표시돼도 상자를 열어 주문한 물건이 맞는지 확인하는 것과 같다. 종료 사유는 "끝났다"만 알려 주고 "맞게 끝났다"는 보장하지 않는다.

## 자세히
(Anthropic "Handling stop reasons" 문서 직접 확인 2026-12)
- **구조화 출력·strict 도구**: 거의 항상 스키마에 맞지만 **드물게 어긋날 수 있다**. Claude 5.5 이후 모델에서는 API가 `schema_enforcement_failed` 종료 사유로 알려 준다. 이때는 **응답을 폐기하고, 그 안의 도구 호출을 실행하지 않는다**.
- **max_tokens와의 관계**: strict 도구를 쓸 때는 어떤 `max_tokens` 종료든 더 큰 한도로 재시도한다(잘린 JSON·도구 입력이 스키마를 깨므로). 잘린 응답의 마지막이 불완전한 `tool_use` 블록이면 `max_tokens`를 올려 재시도.
- **그래도 앱에서 검증하는 이유(이 지도의 정리)**:
  1. 종료 사유가 `end_turn`이어도 의미상(값 범위·필수 관계) 틀릴 수 있다 — 스키마는 형식을 보장할 뿐 사실성은 아니다.
  2. 구형 모델·스키마 미적용 경로·프록시 변환 등에서 검증이 빠질 수 있다.
  3. 후속 시스템(DB 쓰기, API 호출) 앞의 마지막 방어선.
- **절차**: ① 종료 사유 확인(`schema_enforcement_failed`, `max_tokens`, `refusal` 분기) ② 파서·스키마 검증(JSON Schema, Pydantic) ③ 실패 시 폐기·재시도(횟수 제한)·대체 경로 ④ 실패율을 [종료 사유 대시보드](#stop-reason-dashboard)에 기록.
- **주의**: 부분 응답에서 도구 호출을 실행하면 잘못된 인자로 부작용(결제, 삭제)이 날 수 있다. 검증 통과 전에는 실행하지 않는다.

## 그림으로 보기
```mermaid
flowchart TD
  R["응답"] --> S{"stop_reason"}
  S -->|"schema_enforcement_failed"| D["폐기·도구 실행 안 함"]
  S -->|"max_tokens"| H["한도 올려 재시도"]
  S -->|"end_turn / tool_use"| V["스키마·값 검증"]
  V -->|통과| X["실행·저장"]
  V -->|실패| D
```

## 예시
```python
from pydantic import BaseModel, ValidationError
try:
    data = Invoice.model_validate_json(text)   # 스키마 + 값 검증
except ValidationError:
    metrics.incr("schema_fail"); retry_or_fallback()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 종료 후 스키마 검증 | 형식·값을 앱에서 재확인 |
| 구조화 출력(strict) | 생성 단계에서 스키마를 강제 |
| [빈 end_turn 탐지](#empty-end-turn-detection) | 내용이 비었는지 확인 |
| 사실 검증 | 내용이 진짜인지. 스키마로는 불가 |

## 더 읽을거리
- [Handling stop reasons (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — schema_enforcement_failed와 max_tokens 처리(직접 읽음).
