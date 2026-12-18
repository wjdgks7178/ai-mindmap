# 스트림 중 오류

> 스트리밍 응답이 **이미 시작된 뒤**에 생기는 오류. 응답은 이미 HTTP 200으로 시작했기 때문에, 오류는 상태 코드가 아니라 스트림 안의 `error` 이벤트(예: `overloaded_error`)로 도착한다.

## 쉽게 말하면
택배 기사가 "접수 완료" 도장을 찍고 출발했는데, 도중에 길이 막혔다고 문자를 보내오는 상황이다. 접수(200) 기록은 이미 남아 있어서 "접수 실패"로 처리할 수 없고, 도착 전에 별도 연락(error 이벤트)이 온다.

## 자세히
(Anthropic 문서 "Streaming messages"와 "Handle errors"를 2026-12-18에 직접 읽음)
- **왜 200인데 오류인가**: 스트림이 시작되면 API는 이미 200을 반환했다. 그래서 과부하 같은 오류는 `event: error`에 `{"type":"error","error":{"type":"overloaded_error",...}}`로 온다. 비스트리밍이라면 HTTP 529에 해당한다.
- **SDK 동작**: 오류 이벤트를 코드가 직접 받지 않고, **SDK가 스트림을 끝낸 뒤 읽는 코드에 예외로 던진다.** 이때 **SDK는 요청을 재시도하지 않는다.** 예외의 HTTP 상태는 200이거나 없어서, 상태 코드별 분기나 특정 코드 클래스 분기로는 **잡히지 않는다.** 대신 `error.type`(예: `overloaded_error`)을 확인하는 분기가 필요하다. 오류 코드가 있으면 `error_code`로 비교한다.
- **스트림이 실패하는 다른 두 방식**: ① 스트림이 시작되기 전에 요청이 실패(일반 오류 처리) ② 연결이 중간에 끊김 — 오류 이벤트가 오지 않고, 일반 연결 오류 분기가 못 잡을 수 있다(SDK 오류 유형 문서 확인).
- **이어받기**: 실패한 스트림 뒤에 응답을 이어 가는 방법은 문서의 "Error recovery" 절에 있다(이번엔 열람하지 않음).
- **미래 호환**: 새 이벤트 유형이 추가될 수 있으니 모르는 이벤트는 무시하도록 코드를 짠다.
- **함께 볼 것**: 도중에 받은 도구 입력 조각은 불완전하므로 실행하지 않는다 → [부분 JSON 파싱](#partial-json-parsing).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant App as 앱
    participant API as Claude API
    App->>API: 요청 (stream: true)
    API-->>App: 200 + message_start
    API-->>App: content_block_delta ...
    API-->>App: event: error (overloaded_error)
    Note over App: SDK가 스트림 종료 후 예외 발생, 자동 재시도 없음
```
```mermaid
flowchart TD
    E["예외 발생"] --> T{"e.type == overloaded_error?"}
    T -->|"예"| R["대기 후 재요청<br/>또는 이어받기"]
    T -->|"아니오"| X["그대로 다시 던짐"]
```

## 예시
```python
try:
    with client.messages.stream(...) as stream:
        for text in stream.text_stream: print(text, end="")
except anthropic.APIStatusError as e:
    if e.type == "overloaded_error": backoff_and_retry()
    else: raise
```
- 긴 보고서를 스트리밍하다 중간에 끊기면 이미 받은 부분을 보여 주되 "이어서 생성할까요?"를 묻는 UX.
- 교육 포인트: "200 = 성공"이라는 믿음이 스트리밍에서는 깨진다는 점.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스트림 중 오류 | 200으로 시작 후 `error` 이벤트로 도착, SDK 재시도 없음 |
| 시작 전 오류 | 4xx/5xx 상태 코드로 즉시 반환, SDK가 일부 재시도 |
| 연결 끊김 | 오류 이벤트 없이 소켓이 끊김 |
| [재시도와 백오프](#retry-backoff) | 오류 뒤 다시 시도하는 전략 |

## 더 읽을거리
- [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming) — 이벤트 흐름과 Error events 절을 확인.
- [Handle errors](https://platform.claude.com/docs/en/api/handle-errors) — "Handle an error in a stream" 절(재시도 없음, error.type 분기)을 확인.
