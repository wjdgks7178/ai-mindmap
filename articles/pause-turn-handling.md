# pause_turn 처리

> 서버 도구(웹 검색 등)의 서버 쪽 루프가 반복 한도(기본 10)에 닿아 멈추면 `pause_turn`이 오며, **응답 내용을 그대로 어시스턴트 메시지로 붙여 다시 보내** 이어간다.

## 쉽게 말하면
긴 조사 작업을 하다 "쉬는 시간"이 되어 멈춘 직원에게 지금까지의 메모를 돌려주고 "계속하세요"라고 하는 것이다.

## 자세히
(Claude 문서 직접 확인.)
1. 응답 `content`를 **수정 없이** `assistant` 메시지로 추가한다. 아직 결과가 없는 `server_tool_use` 블록도 포함.
2. 같은 `tools`로 재요청한다. 별도 사용자 메시지는 추가하지 않는다.
3. 응답에 `container`가 있으면 ID를 돌려보내 같은 턴의 파일이 유지되게 한다.
```python
for _ in range(5):
    response = client.messages.create(model=..., max_tokens=4096, messages=messages, tools=tools)
    if response.stop_reason != "pause_turn":
        break
    messages.append({"role": "assistant", "content": response.content})
```
- 반복 횟수 상한(예 5)을 두어 무한 루프를 막는다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 앱
  participant C as Claude
  A->>C: 요청
  C-->>A: pause_turn + content
  A->>C: content를 assistant로 붙여 재요청
  C-->>A: end_turn
```

## 예시
웹 검색이 많은 질문에서 pause_turn이 나오면 이어서 호출해 최종 답을 받는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pause_turn | 서버 도구 루프 한도로 일시 정지 |
| max_tokens | 출력 길이 한도 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 2026-12-10 기준 앞부분 직접 읽음(뒤 약 25,000자 미확인).
