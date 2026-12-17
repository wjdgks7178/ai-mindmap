# 스트리밍 응답

> 모델의 답을 다 만든 뒤 한 번에 받지 않고 **생성되는 대로 조각(이벤트)으로 받아** 바로 화면에 보여 주는 방식. 체감 속도를 높이고 긴 요청의 타임아웃을 피한다.

## 쉽게 말하면
편지를 다 쓸 때까지 기다렸다 받는 대신, 상대가 말하는 문장을 실시간 자막처럼 받는 것이다.

## 자세히
(Anthropic 스트리밍 문서, 직접 읽음)
- **켜는 법**: 요청에 `"stream": true`. 서버가 **SSE(server-sent events)** 로 이벤트를 보낸다. Python·TypeScript SDK는 여러 스트리밍 방식(동기·비동기)을 제공한다.
- **이벤트 흐름**: ① `message_start`(내용이 빈 `Message`) ② 콘텐츠 블록마다 `content_block_start` → 여러 `content_block_delta` → `content_block_stop`(블록 `index`는 최종 `content` 배열 순서) ③ 하나 이상의 `message_delta`(최상위 변화, `usage`는 **누적값**) ④ `message_stop`. 중간에 `ping`이 끼어들 수 있다.
- **델타 종류**: `text_delta`(글자), `input_json_delta`(도구 입력의 부분 JSON — 기본적으로 키·값이 완성될 때까지 버퍼링하므로 도구 호출 중에는 이벤트 사이에 지연이 있을 수 있다), `thinking_delta`와 `signature_delta`(생각 블록). 일부 블록(`redacted_thinking`, `web_search_tool_result` 같은 서버 도구 결과)은 델타 없이 통째로 온다.
- **오류**: 스트림 도중 `event: error`(예: `overloaded_error`)가 올 수 있다. SDK를 쓰면 이벤트가 아니라 스트림 읽는 코드에서 예외가 나며, **SDK는 스트림 안의 오류를 재시도하지 않는다**([재시도와 백오프](#retry-backoff)).
- **새 이벤트 타입에 대비**: 버전 정책상 새 이벤트가 추가될 수 있으므로 모르는 타입을 무시하도록 만든다.
- **최종 메시지만 필요할 때**: SDK의 스트림 헬퍼가 내부적으로 스트리밍하고 완성된 `Message`를 돌려준다. **`max_tokens`가 큰 요청에서는 HTTP 타임아웃을 피하려고 SDK가 스트리밍을 요구**한다.
- **UI 구현 요령(해석)**: 텍스트 델타를 이어 붙여 렌더링, 도구 호출은 `content_block_stop`에서 JSON 파싱, 사용자가 취소하면 연결을 닫는다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant 앱
    participant API
    앱->>API: stream=true 요청
    API-->>앱: message_start
    API-->>앱: content_block_start
    API-->>앱: content_block_delta × N (text_delta)
    API-->>앱: content_block_stop
    API-->>앱: message_delta (누적 usage)
    API-->>앱: message_stop
```
```mermaid
flowchart LR
    D["델타 종류"] --> T["text_delta: 글자"]
    D --> J["input_json_delta: 도구 입력"]
    D --> K["thinking_delta: 생각"]
```

## 예시
```python
with client.messages.stream(model="claude-sonnet-5-5", max_tokens=1024,
        messages=[{"role":"user","content":"안녕"}]) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```
- 교육 포인트: 챗봇이 "타이핑하듯" 답하는 이유와 첫 글자까지의 시간(TTFT) 개념.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스트리밍 | 생성 중 조각으로 받음 |
| 비스트리밍 | 완성 후 한 번에 받음 |
| [SSE](#sse-server-sent-events) | 스트리밍에 쓰이는 전송 기술 |
| [최대 출력 토큰](#output-token-limit) | 큰 값에서는 스트리밍이 사실상 필요 |

## 더 읽을거리
- [Streaming messages (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/streaming) — 이벤트 흐름·델타(직접 읽음).
