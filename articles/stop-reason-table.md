# stop_reason 값 표

> Claude Messages API 응답의 `stop_reason`은 **모델이 왜 생성을 멈췄는지**를 알려 주며, 값마다 다음 행동이 다르다.

## 쉽게 말하면
식당 직원이 "주문 끝났습니다 / 접시가 꽉 찼어요 / 주방에 물어보고 올게요 / 못 만듭니다"처럼 이유를 말해 주는 것과 같다. 이유를 들어야 다음에 뭘 할지 안다.

## 자세히
(Claude 문서 2026-12-10 기준 직접 읽음.)
| 값 | 의미 | 할 일 |
|---|---|---|
| `end_turn` | 자연스럽게 끝남 | 응답 사용(비동기 도구가 진행 중이면 결과 전송) |
| `max_tokens` | `max_tokens` 한도 도달 | 한도를 올리거나 이어서 생성 |
| `stop_sequence` | 지정한 stop sequence 출력 | `stop_sequence`로 어느 것인지 확인 |
| `tool_use` | 도구 호출 중 | 도구를 실행해 결과 반환 |
| `pause_turn` | 서버 도구 루프 반복 한도(기본 10) 도달 | 어시스턴트 내용을 돌려보내 이어가기 |
| `refusal` | 응답 거절 | `stop_details` 확인, 대체 모델 재시도 |
| `model_context_window_exceeded` | 응답이 컨텍스트 창을 채움 | 잘린 응답으로 취급 |
- 스트리밍에서는 `message_start`의 `stop_reason`이 `null`이고 `message_delta`에서 값이 온다.
- 오류(HTTP 4xx/5xx)와 stop reason은 다르다: stop reason은 **성공 응답** 본문에 있다.

## 그림으로 보기
```mermaid
flowchart TD
  R["응답"] --> S{"stop_reason"}
  S -->|end_turn| U["사용"]
  S -->|max_tokens| M["한도 상향·이어쓰기"]
  S -->|tool_use| T["도구 실행 후 결과 반환"]
  S -->|pause_turn| P["이어서 재요청"]
  S -->|refusal| F["폴백·재작성"]
```

## 예시
에이전트 루프에서 `tool_use`면 도구 실행, `end_turn`이면 종료하고, 그 외 값은 별도 분기로 처리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| stop_reason | 성공 응답의 종료 사유 |
| HTTP 오류 | 요청 실패 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 2026-12-10 기준 앞부분 직접 읽음(뒤 약 25,000자 미확인).
