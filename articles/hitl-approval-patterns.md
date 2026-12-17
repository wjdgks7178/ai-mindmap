# HITL 승인 패턴

> LangGraph의 `interrupt()`로 만드는 **사람 개입의 세 가지 전형**: 승인/거절, 검토·편집, 정보 요청(검증 반복). 에이전트가 위험한 행동 앞에서 사람의 판단을 받는다.

## 쉽게 말하면
직원이 중요한 결제를 하기 전 "이 건 진행할까요?"라고 상사에게 묻고, 상사가 "승인", "금액을 이렇게 고쳐서", "추가 서류 필요"라고 답하는 세 가지 전형이다.

## 자세히
(LangGraph 공식 문서 *Interrupts*, 직접 읽음)
- **공통 메커니즘**: `interrupt(payload)`로 멈추고 → 호출자에게 payload 전달 → `Command(resume=값)`으로 재개하면 그 값이 `interrupt()`의 반환값. 같은 `thread_id`와 체크포인터 필요.
- **패턴 1 — 승인/거절**: 결정을 `interrupt()`로 받아 `Command(goto="proceed")` 또는 `Command(goto="cancel")`로 분기.
- **패턴 2 — 검토·편집**: 초안을 검토자에게 보내고, 편집된 값을 재개 값으로 받아 상태에 다시 쓴다.
- **패턴 3 — 도구 인터럽트**: 도구 **안에서** `interrupt()`를 호출해 실행 전에 멈추고, 재개 값으로 인자를 덮어쓸 수 있게 한다.
- **패턴 4 — 입력 검증**: 노드 한 번 실행에 `interrupt()`를 한 번만 부르고, 다시 물을 문구를 상태에 저장한 뒤 `add_conditional_edges`로 노드로 되돌린다. `while True` 반복은 재개마다 이전 반복이 재실행되므로 주의.
- **병렬 인터럽트**: 여러 노드가 동시에 멈추면 인터럽트 ID별 값을 매핑해 한 번에 재개.
- **설계 요령(해석)**: 관문 위치는 되돌리기 어려운 행동 직전에 → [관문 위치 기준](#gate-placement-criteria). 사람에게 보여 줄 payload에는 무엇을 하려는지·근거·위험을 담는다. 무응답 시 기본 동작(보류·취소)을 정한다. 재개 시 재실행되므로 앞 코드는 멱등하게 → [멱등한 부수 효과](#idempotent-side-effects).
- **규칙(문서)**: `interrupt()`를 맨몸 `try/except`로 감싸지 말 것, 호출 순서는 매번 같게, JSON 직렬화 가능한 payload만.

## 그림으로 보기
```mermaid
flowchart TD
    A["에이전트: 위험한 행동 직전"] --> I["interrupt(요약·근거)"]
    I --> H["사람"]
    H -->|"승인"| P["proceed"]
    H -->|"거절"| C["cancel"]
    H -->|"편집한 값"| E["수정 후 진행"]
```
```mermaid
sequenceDiagram
    participant 그래프
    participant 사람
    그래프->>사람: interrupt(payload)
    사람->>그래프: Command(resume=값)
    그래프->>그래프: 같은 thread_id로 재개
```

## 예시
```python
def refund_node(state):
    decision = interrupt({"action":"refund","amount":state["amount"],"reason":state["reason"]})
    return Command(goto="do_refund" if decision=="approve" else "cancel")
```
- 교육 포인트: "AI에게 맡기되 결정적 순간엔 사람이 서명한다"의 구현을 보여 주는 예.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 승인 패턴 | 예·아니오 결정 |
| 편집 패턴 | 값을 고쳐서 계속 |
| 검증 반복 | 입력이 올바를 때까지 되묻기 |
| [정적 중단점](#interrupt-before-after) | 디버깅용(HITL 비권장) |

## 더 읽을거리
- [Interrupts (LangGraph)](https://docs.langchain.com/oss/python/langgraph/interrupts) — 패턴과 규칙(직접 읽음).
