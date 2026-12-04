# interrupt 앞 코드의 멱등성

> LangGraph에서 `interrupt()` 뒤에 재개하면 **노드가 처음부터 다시 실행**된다. 그래서 `interrupt()` 앞에 있는 부작용(메일 발송, 결제, DB 쓰기)은 두 번 일어나도 안전한 **멱등** 작업이어야 한다.

## 쉽게 말하면
책을 읽다가 중간에 전화를 받고 돌아오면 "마음속 책갈피"가 아니라 **그 장의 첫 줄부터** 다시 읽어야 하는 책이라고 생각해 보자. 첫 줄에 "택배 신청서 제출"이 적혀 있으면 돌아올 때마다 신청서를 또 낸다.

## 자세히
(출처: LangGraph 공식 문서 Interrupts 페이지, 2026-12-04 열어 확인.)
- **재개 동작(문서)**: 상태는 체크포인터로 저장되고, 재개하면 "the runtime restarts the entire node from the beginning". `interrupt()`를 호출한 그 줄에서 이어지지 않으며 **앞쪽 코드가 다시 돈다**. 재개 값은 `Command(resume=...)`로 주고 그 값이 `interrupt()`의 반환값이 된다. 같은 thread ID를 써야 하고 운영에서는 내구성 있는 체크포인터를 권한다.
- **멱등 규칙(문서)**: 재실행되므로 "side effects called before interrupt should (ideally) be idempotent." 가능하면 부작용을 interrupt 뒤나 **별도 노드**에 둔다.
- **함께 지킬 규칙(문서)**: 넓은 try/except로 감싸지 말 것(예외가 삼켜져 interrupt가 전달되지 않음), 한 노드 안 interrupt는 **인덱스로 매칭**되므로 순서를 조건부로 바꾸거나 건너뛰지 말 것, interrupt에 넘기는 값은 JSON 직렬화 가능해야 함.
- **패턴(해석)**: ① 승인 요청 → 노드 A(`interrupt`로 승인 받기) ② 승인 뒤 부작용은 노드 B에서 실행. 또는 멱등 키(요청 ID)를 붙여 중복 실행을 무시.
- **멱등이란**: 같은 작업을 여러 번 해도 결과가 한 번 한 것과 같음. 예: "주문 123을 승인 상태로 설정"은 멱등, "승인 메일 한 통 보내기"는 아님.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant G as 그래프
  participant N as 노드
  participant H as 사람
  G->>N: 1차 실행: 앞 코드 → interrupt
  N->>H: 승인 요청 후 중단(저장)
  H->>G: Command resume=승인
  G->>N: 2차 실행: 노드를 처음부터 다시
  Note over N: 앞 코드가 한 번 더 실행됨
```
```mermaid
flowchart LR
  A["노드 A: 승인 받기 interrupt"] --> B["노드 B: 메일 발송·결제"]
```

## 예시
```python
def approve(state):
    send_email(state)          # 위험: 재개 때 또 발송됨
    ok = interrupt("승인할까요?")
    return {"ok": ok}
```
고치기: 메일 발송을 `approve` 다음 노드로 옮기거나, `send_email`에 요청 ID 기반 중복 방지를 넣는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 멱등성 | 여러 번 실행해도 결과가 같음 |
| [사람 승인 게이트](#human-approval-gate) | 사람 확인을 받는 지점 |
| 체크포인트 | 상태 저장(재개용) |
| 노드 분리 | 부작용을 별도 노드로 옮겨 재실행 범위를 좁힘 |

## 더 읽을거리
- [LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — 재개 동작과 규칙(열어 확인).
