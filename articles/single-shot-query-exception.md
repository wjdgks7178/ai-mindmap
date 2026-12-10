# 단발 query의 예외 동작

> 단발(single-shot) `query()`는 **오류 결과를 먼저 내보낸 뒤 예외를 던진다.** 그래서 반복문을 try로 감싸야 오류 이후 코드가 계속된다.

## 쉽게 말하면
택배가 오배송되면 기사님이 "오배송 확인서"를 건네고(결과 메시지) 나서 현장에서 사고 보고를 올리는(예외) 순서와 같다.

## 자세히
(Agent SDK 에이전트 루프 문서 직접 확인.)
- 오류 결과(`error_max_turns`, `error_max_budget_usd` 등)로 끝나면 단발 `query()`는 **마지막 결과 메시지를 내보낸 다음** `Reached maximum number of turns` 같은 오류 텍스트로 예외를 발생시킨다. 하위 Claude Code 프로세스도 0이 아닌 코드로 종료.
- 스트리밍 입력 세션은 계속 살아 있어 메시지를 더 보낼 수 있다(세션 충돌 제외). TS에서는 마지막 응답이 오류 결과로 끝나면 루프가 예외를 던진다.
- 결과 메시지에는 `total_cost_usd`, `usage`, `num_turns`, `session_id`가 모든 subtype에 있어 오류 뒤에도 비용 추적과 resume이 가능하다.
```python
try:
    async for m in query(prompt=...):
        ...
except Exception as e:
    print(e)  # 결과는 이미 처리됨
```

## 그림으로 보기
```mermaid
sequenceDiagram
  participant Q as query()
  participant A as 앱
  Q-->>A: 오류 결과 메시지 (비용·session_id 포함)
  Q-->>A: 예외 발생
  A->>A: try/except에서 후속 처리
```

## 예시
한도 도달 후 session_id로 한도를 올려 resume하려면 예외를 잡아 둬야 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 단발 query | 결과 후 예외 |
| 스트리밍 입력 | 세션 유지 |

## 더 읽을거리
- [Agent SDK: How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 직접 읽음.
