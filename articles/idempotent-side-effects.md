# 멱등한 부수 효과 (interrupt 재개 대비)

> LangGraph에서 `interrupt()` 뒤에 재개하면 **노드가 처음부터 다시 실행**되므로, interrupt 앞의 부수 효과(DB 쓰기·메시지 발송)는 **여러 번 실행돼도 결과가 같게**(멱등) 만들거나 interrupt 뒤로 옮겨야 한다.

## 쉽게 말하면
영화 보다가 일시정지했다가 다시 틀면 "처음부터" 재생되는 플레이어를 생각해 보자. 앞부분에서 "결제"를 눌러 두었다면 재생할 때마다 결제가 또 일어난다. 결제를 "이미 했으면 건너뛰기"로 만들어야 한다.

## 자세히
(LangGraph 공식 문서 *Interrupts*, docs.langchain.com, 직접 읽음)
- **재개 동작**: `interrupt(value)`는 실행을 멈추고 체크포인터로 상태를 저장한다. `Command(resume=...)`로 재호출하면 그 값이 `interrupt()`의 반환값이 되지만, **노드는 처음부터 다시 시작**하므로 `interrupt()` 앞 코드가 다시 실행된다.
- **대책(문서)**: interrupt 앞의 부수 효과는 **멱등**하게(예: upsert) 만들거나 **interrupt 뒤로 옮긴다.**
- **패턴(해석)**
  | 문제 | 안전한 설계 |
  |---|---|
  | `insert` 후 interrupt | `upsert`(고유 키)로 두 번 실행돼도 한 행 |
  | 메일 발송 후 interrupt | 승인 후에 발송, 또는 발송 ID로 중복 방지 |
  | 외부 API 결제 호출 | 멱등성 키(Idempotency-Key) 사용 → [멱등성 키](#idempotency-key) |
  | 카운터 증가 | 값을 덮어쓰는 방식(상태에 최종값 저장) |
- **더 안전한 구조**: 노드를 나눈다 — "준비·검증 노드 → 승인(interrupt) 전용 노드 → 실행 노드". interrupt 노드에는 부수 효과를 두지 않는다.
- **규칙(문서)**: `interrupt()`를 맨몸 `try/except`로 감싸지 말 것(멈춤 예외를 삼킴), 호출 순서를 매 실행 동일하게 유지(인덱스 기반 매칭), JSON 직렬화 가능한 페이로드만.
- **연결**: 재시도에서도 같은 문제가 생긴다 → [재시도와 지수 백오프](#retry-backoff), [도구 호출 오류 처리](#tool-call-error-handling).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant 노드
    participant 외부시스템
    노드->>외부시스템: (1) 부수 효과 실행
    노드->>노드: interrupt() 멈춤
    Note over 노드: 사람이 승인
    노드->>외부시스템: (재개 시 다시 1번 실행!)
    Note over 외부시스템: 멱등이 아니면 중복
```
```mermaid
flowchart LR
    P["준비 노드"] --> I["승인 노드: interrupt만"] --> E["실행 노드: 부수 효과"]
```

## 예시
```python
def approval_node(state):
    approved = interrupt("이 환불을 승인할까요?")   # 재개 시 이 노드가 처음부터 다시 실행
    return {"approved": approved}
# 환불 실행은 별도 노드(approved가 True일 때만)로 분리하고 Idempotency-Key를 사용
```
- 교육 포인트: "다시 눌러도 같은 결과" = 멱등. 은행 이체 버튼을 두 번 눌렀을 때를 비유로.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 멱등 | 여러 번 해도 결과 같음 |
| [멱등성 키](#idempotency-key) | 멱등을 구현하는 한 방법 |
| [interrupt](#langgraph-interrupt) | 사람 개입을 위한 멈춤 |
| [체크포인터](#langgraph-checkpointer) | 상태 저장 장치 |

## 더 읽을거리
- [Interrupts (LangGraph)](https://docs.langchain.com/oss/python/langgraph/interrupts) — 재개 시 재실행과 규칙(직접 읽음).
