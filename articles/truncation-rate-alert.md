# 잘림 비율 알림

> `stop_reason`이 **`max_tokens`(또는 컨텍스트 창 초과)인 응답의 비율**이 기준선을 넘으면 알리는 모니터링. 잘린 응답은 불완전한 결과일 수 있다.

## 쉽게 말하면
원고가 지면 한도 때문에 중간에 끊긴 비율이 갑자기 늘면 편집자에게 알려야 한다.

## 자세히
(Claude 문서 직접 확인.)
- `max_tokens`: 응답이 `max_tokens` 한도에 도달 → 한도를 올리거나 **이어서 생성**.
- `model_context_window_exceeded`: 응답이 컨텍스트 창을 채움 → **잘린 응답**으로 취급.
- 알림 조건 예(일반): 일 단위 `max_tokens` 비율이 평소의 2배 초과.
- 구조화 출력(JSON)이 잘리면 파싱이 실패하므로 특히 중요하다([거절·incomplete 처리](#refusal-handling)).

## 그림으로 보기
```mermaid
flowchart TD
  R["응답"] --> S{"max_tokens / context 초과?"}
  S -->|예| T["잘림 카운트"]
  T --> A["비율 > 기준선×2 → 알림"]
```

## 예시
JSON 응답이 중간에 끊겨 파싱 오류가 늘면 잘림 비율부터 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 잘림 | 불완전 출력 |
| 정상 종료 | end_turn |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 2026-12-10 기준 앞부분 직접 읽음.
