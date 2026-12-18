# 부분 JSON 파싱

> 스트리밍 응답에서 도구 호출의 입력(JSON)이 **조각난 문자열(`input_json_delta`의 `partial_json`)로 조금씩 도착할 때, 그 조각을 모아 완성된 JSON 객체로 만드는 일.** 중간 조각은 문법상 불완전해서 그대로는 `json.loads`가 실패한다.

## 쉽게 말하면
편지가 한 글자씩 팩스로 들어온다고 하자. 중간에 읽으면 "저는 서울에 사…"처럼 뜻이 끊긴다. 마지막 장까지 다 받은 뒤에야 한 통의 편지로 읽을 수 있다. 부분 JSON도 마지막 조각까지 모아야 한 개의 객체가 된다.

## 자세히
(Anthropic 문서 "Streaming messages"를 2026-12-18에 직접 읽음)
- **이벤트 흐름**: `content_block_start` → 여러 `content_block_delta` → `content_block_stop`. 도구 호출 블록의 델타는 `input_json_delta`이고 그 안의 `partial_json`이 조각 문자열이다.
- **문서의 설명**: 델타는 **부분 JSON 문자열**이지만 최종 `tool_use.input`은 **항상 객체**다. 조각을 이어 붙이다가 **`content_block_stop`을 받으면 파싱**하거나, Pydantic의 부분 JSON 파싱 같은 라이브러리, 또는 SDK 스트리밍 도우미를 쓴다. Python·TypeScript SDK 도우미는 파싱된 `input`을 **스트리밍 도중에 점진적으로** 보여 주기도 한다.
- **실제 조각 예(문서의 예시 이벤트)**: `""` → `{"location":` → ` "San` → ` Francisc` → `o,` → ` CA"}`. 마지막 조각이 와야 완결.
- **직접 확인(2026-12-18)**: 위 조각을 차례로 이어 붙이며 `json.loads`를 시도하면 마지막 조각 전까지 전부 실패하고, 마지막에 `{'location': 'San Francisco, CA'}`로 성공한다.
- **왜 부분 파싱을 쓰나**: 입력이 길 때(코드, 긴 문서) 완성 전에 일부 필드를 화면에 먼저 보여 주거나 검증을 시작하려는 용도. 조건: 아직 오지 않은 필드는 비어 있다고 보고 다룬다.
- **주의**: 스트림 중간에 오류 이벤트(`overloaded_error` 등)가 올 수 있고, 그때 모은 조각은 불완전하므로 **실행하지 않고 버린다**. 입력이 `max_tokens`로 잘린 경우도 마찬가지 → [stop_reason](#stop-reason).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant API as Claude API
    participant App as 앱
    API->>App: content_block_start (tool_use)
    API->>App: input_json_delta {"location":
    API->>App: input_json_delta "San Francisco
    API->>App: input_json_delta , CA"}
    API->>App: content_block_stop
    App->>App: 이어 붙인 문자열 파싱 → 객체
```
```mermaid
flowchart TD
    D["partial_json 조각 도착"] --> B["버퍼에 이어 붙임"]
    B --> S{"content_block_stop?"}
    S -->|"아니오"| D
    S -->|"예"| P["json.loads → input 객체"]
    P --> X["도구 실행"]
```

## 예시
```python
buf = ""
for chunk in partial_json_chunks:
    buf += chunk
tool_input = json.loads(buf)   # 블록이 끝난 뒤에 한 번만
```
- 코드 작성 도구의 `content` 필드가 긴 경우, 부분 파싱으로 코드가 써지는 모습을 화면에 실시간 표시.
- 교육 포인트: "스트리밍은 글자만 흘러오는 것이 아니라 도구 입력도 흘러온다"를 보여 주는 개념.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 부분 JSON 파싱 | 도착 중인 JSON을 이어 붙여 완성 |
| [잘린 JSON 복구](#incomplete-json-recovery) | 끝내 닫히지 않은 JSON을 수습하는 문제 |
| [스트리밍 응답](#streaming-responses) | 이벤트로 나눠 받는 전송 방식 전체 |
| [구조화 출력](#structured-outputs) | 스키마에 맞는 출력을 보장하는 기능 |

## 더 읽을거리
- [Streaming messages (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/streaming) — Input JSON delta 절과 이벤트 예시를 확인.
