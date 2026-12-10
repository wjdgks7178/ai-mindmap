# 스트리밍의 stop_reason

> 스트리밍 응답에서는 **`message_start`의 `stop_reason`이 `null`이고 `message_delta` 이벤트에서 값이 제공**된다. 끝까지 받아야 종료 사유를 알 수 있다.

## 쉽게 말하면
경기 중에는 승패를 알 수 없고 종료 휘슬이 울려야 결과가 정해지는 것과 같다.

## 자세히
(Claude 문서 직접 확인.)
- 문서: 스트리밍에서는 `message_start`에서 `stop_reason`이 `null`이며 **`message_delta`** 에서 값이 주어진다.
- 그래서 스트림 도중 종료 사유로 분기하지 말고 스트림이 끝난 뒤(또는 `message_delta` 수신 뒤) 판단한다.
- 스트림이 중간에 끊기면 stop_reason이 없을 수 있다(연결 오류 처리 필요).
- 오류(HTTP 4xx/5xx)와는 다른 개념이다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant A as API
  A-->>C: message_start (stop_reason=null)
  A-->>C: content deltas
  A-->>C: message_delta (stop_reason=end_turn)
```

## 예시
스트리밍 UI는 message_delta를 받은 뒤 "생성 완료/잘림" 상태를 표시.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| message_start | stop_reason null |
| message_delta | 값 제공 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 직접 읽음.
