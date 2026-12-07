# 승인 흐름 설계

> LangGraph에서 사람의 예/아니오 또는 수정 입력을 받아 다음 경로를 정하는 승인 단계 설계. `interrupt()`로 멈추고 `Command(resume=...)`로 재개한다.

## 쉽게 말하면
이메일 발송 전에 초안을 사람에게 보여 주고 "보내도 될까요?" 하고 기다리는 단계다. 사람은 승인("yes"), 거절("no"), 또는 수정본을 돌려줄 수 있고, 시스템은 그에 따라 보내기·취소·수정 후 보내기로 갈라진다.

## 자세히
(LangGraph 문서 「Interrupts」와 `langgraph` 1.2.25를 이 루틴에서 격리 venv에 설치해 직접 실행)
- **필요 조건(문서)**: `interrupt()`는 상태를 저장할 체크포인터와 재개 대상을 알려 줄 `thread_id`가 필요하다. 전달 값은 JSON으로 직렬화 가능해야 한다. 재개는 같은 스레드에 `Command(resume=값)`로 호출하고 그 값이 `interrupt()`의 반환값이 된다.
- **직접 실행한 설계**: 노드 `write`(초안 생성) → `approve`(`interrupt({"question":..., "draft":...})`로 대기 후 응답으로 분기) → `send`/`revise`/`cancel`. 응답이 `"yes"`면 `Command(goto="send")`, `"no"`면 `goto="cancel"`, 그 외 문자열은 수정본으로 보고 `Command(update={"draft": 응답}, goto="revise")`.
- **실행 결과**(체크포인터 `InMemorySaver`, 스레드 3개):

| 스레드 | 재개 값 | 최종 상태 |
|---|---|---|
| a | `"yes"` | `sent: Hello customer, refund approved.` |
| b | `"no"` | `cancelled` |
| c | `"Hi, we will refund within 3 days."` | `revised then sent: Hi, we will refund within 3 days.` |

  각 호출의 첫 `invoke`는 `__interrupt__` 결과로 `{'question': 'Send this draft?', 'draft': '...'}`를 반환하고 멈췄다. 이메일 발송 함수는 승인된 스레드 a에서만 1회 호출됐다.
- **설계 포인트**:
  1. **질문 payload에 맥락 담기**: 사람이 판단할 초안·근거를 함께 넘긴다.
  2. **세 가지 응답**: 승인·거절·수정. 수정은 상태를 갱신한 뒤 다음 단계로.
  3. **부작용은 승인 뒤에**: 외부 전송은 승인 이후 노드에 둔다. 아래 [도구 멱등성](#agent-tool-idempotency) 참고.
  4. **검증 실패 시**: 문서는 입력 검증이 필요하면 노드 안에서 루프를 돌리지 말고 조건부 엣지로 같은 노드로 돌아가라고 권한다.
- 문서의 흔한 패턴: 질문과 세부 정보로 `interrupt()`를 호출 → `True`면 진행 노드, `False`면 취소 노드로 라우팅.
- 연관: [Command: goto와 update](#command-goto-update), [휴먼 인 더 루프](#human-in-the-loop).

## 그림으로 보기
```mermaid
flowchart LR
    W["초안 작성"] --> A["approve: interrupt"] -->|yes| S["보내기"]
    A -->|no| C["취소"]
    A -->|수정본| R["update 후 revise"]
```

```mermaid
sequenceDiagram
    participant G as 그래프
    participant H as 사람
    G->>H: interrupt(질문+초안)
    H->>G: Command(resume=응답)
    G->>G: 응답에 따라 분기
```

## 예시
```python
ans = interrupt({"question": "Send this draft?", "draft": s["draft"]})
if ans == "yes": return Command(goto="send")
if ans == "no":  return Command(goto="cancel")
return Command(update={"draft": ans}, goto="revise")
```
- 환불 안내 메일, 결제 승인, 데이터 삭제 전 확인 등 되돌리기 어려운 작업 앞.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `interrupt()` | 실행을 멈추고 사람 입력 대기 |
| `Command(resume)` | 멈춘 곳 재개 |
| 승인 큐 | 무인 실행에서 승인을 쌓아 두기 |
| 정적 브레이크포인트 | 고정 지점에서 멈춤(다른 기능) |

## 더 읽을거리
- [LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — interrupt 규칙과 승인 패턴
- [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) — Command(resume)
