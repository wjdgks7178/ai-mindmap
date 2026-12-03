# 사람 승인 게이트

> 이메일 발송·결제·삭제처럼 **되돌리기 어려운 동작 직전에 에이전트를 멈추고 사람이 승인·거절·수정하게 하는** 설계다. LangGraph에서는 `interrupt()`로 구현한다.

## 쉽게 말하면
회사의 **결재 도장**이다. 신입(에이전트)이 기안(제안)까지는 알아서 하지만, 100만 원 이상 결제 직전에는 팀장이 도장을 찍어야 진행된다. 도장이 찍힐 때까지 서류는 책상 위에서 기다린다.

## 자세히
(출처: LangGraph 공식 문서 "Interrupts"를 열어 확인, 2026-12-03. API·버전 조건은 바뀔 수 있다.)
- **핵심**: `interrupt()`는 노드 중간 어디서든 그래프를 **일시 정지**하고 상태를 저장한 뒤 외부 입력을 **무기한** 기다린다. `interrupt()`에 넘긴 값은 호출자에게 전달된다.
- **필요 조건**: ① 상태를 저장하는 **체크포인터**(운영에서는 영속형 → [PostgresSaver](#postgres-saver)) ② config의 **`thread_id`**(같은 값이면 이어서, 새 값이면 새 스레드) ③ **JSON 직렬화 가능**한 페이로드.
- **재개**: 같은 `thread_id`로 `Command(resume=...)`를 담아 다시 호출한다. resume 값이 `interrupt()` 호출의 **반환값**이 된다. `response_schema`(`langgraph>=1.2.12`)로 재개 값을 Pydantic 등으로 검증할 수 있다.
- **대표 패턴**: **승인/거절**(중요 동작 전에 interrupt, True/False로 분기), **검토·수정**(생성물을 보여 주고 사람이 고친 버전을 상태에 저장), **도구 안 interrupt**(도구가 호출될 때마다 승인), 병렬 분기의 **다중 interrupt**(ID→값 매핑으로 한 번에 재개), **입력 검증**(재질문을 상태에 저장하고 조건부 간선으로 재진입).
- **규칙(문서)**
  - `interrupt()`를 **맨 `try/except`로 감싸지 말 것** — 예외를 발생시켜 동작하므로 광범위한 핸들러가 삼켜 버린다.
  - **재개하면 노드가 처음부터 다시 실행**된다 → `interrupt()` 앞의 코드가 재실행되므로 **부작용은 멱등하게** 하거나 interrupt **뒤에** 둔다.
  - interrupt 호출 **순서를 고정**(재개 값은 위치로 매칭). `while True` 루프로 감싸지 말고 조건부 간선으로.
  - 직렬화 불가능한 값(함수·인스턴스)은 넘기지 않는다. 서브그래프는 자기 노드 시작부터 재개되고 부모 노드도 다시 시작.
- **언제 게이트를 두나(일반론)**: 외부로 나가는 동작(메일·결제·게시), 삭제·덮어쓰기, 비용이 큰 호출, 신뢰도가 낮은 판단. 모든 단계에 두면 자동화 의미가 없으므로 **위험도 기준**으로 선택한다.
- **디버깅**: 정적 중단점(`interrupt_before`/`interrupt_after`)은 단계별 실행 확인에 유용하나 사람 개입 워크플로에는 `interrupt()`를 권장.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant G as 그래프
  participant H as 사람
  G->>G: 초안 작성
  G->>H: interrupt: 이 메일을 보낼까요?
  H-->>G: Command(resume=True)
  G->>G: 메일 발송
```
```mermaid
flowchart TD
  A["에이전트 제안"] --> R{"위험도"}
  R -->|"낮음"| AU["자동 실행"]
  R -->|"높음"| GATE["사람 승인 대기"]
  GATE -->|"승인"| EX["실행"]
  GATE -->|"거절"| CA["취소·수정"]
```

## 예시
```python
from langgraph.types import interrupt, Command
def approval_node(state):
    approved = interrupt({"question": "이 환불을 승인할까요?", "amount": state["amount"]})
    return Command(goto="refund" if approved else "cancel")
# 재개: graph.invoke(Command(resume=True), config={"configurable": {"thread_id": "t1"}})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사람 승인 게이트 | 실행 전 사람이 판단 |
| 가드레일(자동) | 규칙·모델이 자동으로 차단 |
| [PreToolUse 훅](#pretooluse-hook) | 도구 실행 직전 검사(자동 규칙, `ask`로 사람 호출도 가능) |
| 정적 중단점 | 디버깅용 멈춤 |
| [what-if 디버깅](#what-if-debugging) | 저장된 체크포인트로 되돌려 재실행 |

## 더 읽을거리
- [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — interrupt·Command(resume)·패턴과 규칙(열어서 확인).
