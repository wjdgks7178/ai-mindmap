# refusal 종료 처리

> 모델이 안전 정책 때문에 응답을 거절하면 API 응답의 `stop_reason`이 `refusal`이 된다. 이를 일반 완료와 구분해 감지하고, 원인 범주(`stop_details`)를 보고 재시도·대체 모델·프롬프트 수정 중 맞는 대응을 하는 처리.

## 쉽게 말하면
은행 창구에서 "이 거래는 처리할 수 없습니다"라는 거절 사유서를 받는 것과 같다. 창구가 고장 난 것이 아니고 정책에 걸린 것이므로, 같은 요청을 반복해도 소용없고 사유에 따라 다른 방법(다른 창구, 서류 수정)을 써야 한다.

## 자세히
(Anthropic API 문서 "Handling stop reasons" 직접 확인 2026-12. 문서 뒤 일부(약 2.4만 자)는 읽지 못했고, 환불·과금 세부는 다루지 못했다.)
- **stop_reason 값(문서 표)**: `end_turn`(자연 종료), `max_tokens`(한도에 걸려 잘림), `stop_sequence`, `tool_use`(도구 호출 요청), `pause_turn`(서버 도구 루프가 반복 한도(기본 10)에 도달), **`refusal`(응답 거절)**, `model_context_window_exceeded`(컨텍스트 창이 응답으로 가득 참, 잘린 응답으로 취급).
- **refusal 처리(문서)**:
  - `stop_details`가 거절을 일으킨 **정책 범주**를 알려 준다. 다른 종료 사유에서는 `null`이다.
  - 많은 Claude 모델에서 거절된 요청을 **다른 모델로 재시도**(서버 측 또는 클라이언트 측 폴백)해 응답을 받을 수 있다. Claude Haiku 5.5는 서버 측 폴백이 없어 클라이언트 측 폴백을 쓴다고 한다.
  - `reasoning_extraction` 범주 거절은 다른 모델로 재시도하지 말고 **프롬프트를 바꾼다**.
  - 거절의 과금 세부는 별도 문서("Refusals and fallback", "Fallback credit")에 있다고만 되어 있어 이번엔 확인하지 못했다.
- **분기 코드 패턴(문서)**: `match response.stop_reason`으로 `tool_use`·`max_tokens`·`pause_turn`·`refusal`을 각각 다른 함수로 보낸다. 기본은 `end_turn`·`stop_sequence`일 때 텍스트 블록을 꺼낸다.
- **모범 사례(문서)**: ① 성공 응답이라도 항상 `stop_reason`을 확인 ② 잘린 응답은 이어 쓰거나 독자에게 표시 ③ 서버 도구를 쓰는 에이전트 루프는 `pause_turn` 처리 ④ HTTP 오류(429·500)와 종료 사유를 분리 ⑤ 스트리밍은 `message_delta` 이벤트에서 `stop_reason`을 읽는다(`message_start`에서는 null).
- **에이전트 SDK와의 연결**: 에이전트 결과 메시지에도 `stop_reason`이 있어 `refusal`을 감지할 수 있다([결과 subtype 처리](#result-subtype-handling)).
- **운영 점검(이 지도의 제안)**: 거절 비율을 [종료 사유 로그](#stop-reason-logging)로 모니터링한다. 갑자기 늘면 프롬프트·입력 변화나 정책 오탐을 의심한다. 거절 응답을 사용자에게 그대로 노출하지 말고 이유에 맞는 안내와 대안을 제공한다. 정책 우회를 시도하는 방식의 재시도 설계는 하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  R["응답 도착"] --> S{"stop_reason"}
  S -->|end_turn| U["결과 사용"]
  S -->|max_tokens| T["이어 쓰기·잘림 표시"]
  S -->|tool_use| TU["도구 실행"]
  S -->|refusal| F["stop_details 확인"]
  F --> D["폴백 모델 또는 프롬프트 수정"]
```
```mermaid
flowchart TD
  X["refusal"] --> C{"범주"}
  C -->|"reasoning_extraction"| P["프롬프트 변경"]
  C -->|"그 외"| M["다른 모델로 재시도 검토"]
```

## 예시
문서 분류 서비스가 `stop_reason == "refusal"`을 받으면 `stop_details`를 로그에 남기고 해당 건을 "자동 처리 불가"로 표시해 사람 검토 큐로 넘긴다. 하루 거절율이 0.1%에서 2%로 뛰면 입력 데이터가 바뀌었는지 조사한다(가상 운영).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `refusal` | 안전 정책으로 응답 거절 |
| `max_tokens` | 출력 한도에 닿아 잘림 |
| HTTP 오류 | 요청 자체가 실패(4xx·5xx) |
| [결과 subtype](#result-subtype-handling) | 에이전트 루프의 종료 상태, stop_reason과 별도 필드 |

## 더 읽을거리
- [Handling stop reasons (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 종료 사유 표와 refusal 처리(직접 확인, 1차 출처, 일부만).
