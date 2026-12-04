# 도구 안 interrupt

> 승인 로직을 그래프 노드가 아니라 **도구(tool) 함수 안에 넣는** 패턴이다. LLM이 그 도구를 호출할 때마다 `interrupt()`가 실행돼 실행이 멈추고 사람의 결정을 기다린다.

## 쉽게 말하면
금고 문 자체에 잠금장치를 다는 것과 같다. 어떤 방에서 누가 금고를 열려 해도 같은 확인 절차가 작동하므로, 방마다 경비원을 따로 세울 필요가 없다.

## 자세히
(출처: LangGraph 공식 문서 Interrupts 페이지, 2026-12-04 열어 확인.)
- **코드 형태(문서)**: `@tool` 함수 안에서 `interrupt({...})`를 호출해 작업 내용(받는 사람, 제목, 본문, "승인할까요?")을 넘기고, 재개 값에 따라 실행하거나 "취소됨"을 반환한다. 재개 값으로 **도구 입력을 덮어쓸 수도 있다**(예: 제목 수정).
- **노드 방식과 차이(문서)**: 노드 방식은 `Command(goto="proceed" | "cancel")`로 다음 노드를 분기하며 "그래프의 특정 단계"에 게이트를 건다. 도구 안 방식은 "승인 로직이 도구와 함께 있어 그래프의 여러 곳에서 재사용" 가능하고, LLM은 도구를 평소처럼 호출한다.
- **주의(문서)**: 재개하면 노드가 처음부터 다시 실행되므로 `interrupt()` 앞의 부작용은 멱등이어야 한다([관련 노드](#idempotent-before-interrupt)). 넓은 try/except로 감싸지 말 것. 체크포인터와 같은 thread ID가 필요하다.
- **선택 기준(해석)**: 위험한 도구가 여러 에이전트·그래프에서 공유되면 도구 안, 특정 업무 단계 하나에만 게이트가 필요하면 노드.
- **한 노드에서 여러 도구 호출**: 여러 interrupt가 한꺼번에 생길 수 있으니 승인 UI가 어떤 호출에 대한 것인지 식별자를 포함해야 한다(해석).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant L as LLM
  participant T as send_email 도구
  participant H as 사람
  L->>T: 메일 보내기 호출
  T->>H: interrupt: 승인 요청
  H->>T: resume {action: approve, subject 수정}
  T-->>L: "메일 발송됨"
```
```mermaid
flowchart LR
  N["노드 방식: 단계 앞에 게이트"] --- D["어디에 둘까"] --- T["도구 방식: 도구 호출마다 게이트"]
```

## 예시
- 결제·삭제·외부 메일처럼 되돌릴 수 없는 도구 3개에 같은 승인 데코레이터를 씌워 모든 에이전트가 공유.
- 사람이 승인하면서 제목·금액을 고쳐 `resume`으로 돌려주면 도구가 수정된 값으로 실행된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 안 interrupt | 도구 호출마다 멈춤, 재사용 쉬움 |
| 노드 interrupt | 특정 그래프 단계에서 멈춤 |
| [사람 승인 게이트](#human-approval-gate) | 두 방식의 상위 개념 |
| [interrupt 앞 코드의 멱등성](#idempotent-before-interrupt) | 두 방식 모두의 주의사항 |

## 더 읽을거리
- [LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — 도구 안 interrupt 예제(열어 확인).
