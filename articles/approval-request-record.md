# 승인 요청 레코드

> 사람의 승인이 필요한 일을 대기열에 올릴 때 쓰는 **항목 형식**: 무엇을, 왜, 얼마나 위험한지, 언제까지 응답이 없으면 어떻게 할지를 한 덩어리로 담는다.

## 쉽게 말하면
결재 서류의 "결재 요청서" 양식이다. 결재자가 서류만 보고도 "무슨 일인지, 왜 필요한지, 위험은 무엇인지, 언제까지 정해야 하는지"를 알 수 있어야 빠르고 정확하게 승인하거나 거절할 수 있다.

## 자세히
- **LangGraph의 기본 틀(공식 interrupts 문서)**: `interrupt(value)`가 노드 실행을 멈추고, `value`(JSON 직렬화 가능한 값)가 호출자에게 노출된다. 예시는 `{"question": "Proceed?", "details": state["action_details"]}`. 재개는 `Command(resume=True)`처럼 값을 돌려주면 `interrupt()`의 반환값이 된다. 같은 `thread_id`가 필요하고 상태 저장용 **체크포인터**(운영에서는 DB 기반)가 필수.
- **권장 필드(이 노드의 설계 제안, 출처 문서 밖)**:
  - `id`, `created_at`
  - `action`: 할 일 한 줄(예: "고객 환불 50만 원 실행")
  - `reason`: 왜 필요한가, 에이전트가 판단한 근거
  - `risk`: low/medium/high와 한 줄 이유([위험 단계화](#risk-tiering))
  - `evidence`/`links`: 관련 로그·문서
  - `options`: approve / reject / edit(수정 승인)
  - `expires_at`와 `default_on_expiry`([만료와 기본 동작](#approval-expiry-default))
  - `requested_by`, `decided_by`, `decided_at`, `comment`
- **설계 원칙**: ① 결재자 혼자 서류만으로 판단 가능(맥락 자립) ② JSON 직렬화 가능한 단순 값 ③ 에이전트가 만든 요약은 근거(원문 링크)와 함께 — 요약이 틀릴 수 있다 ④ 결정 기록은 감사 로그로 보존.
- **LangGraph 규칙(문서)**: `interrupt()`를 bare try/except로 감싸지 말 것, 재개 시 노드가 처음부터 다시 실행되므로 interrupt 앞의 부작용은 멱등이어야 하며 가능하면 interrupt 뒤로 옮길 것, interrupt 호출은 결정적 순서로. 문서는 타임아웃을 제공하지 않으므로 만료는 직접 구현해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["에이전트: 위험 행동 필요"] --> R["승인 요청 레코드 작성<br/>action·reason·risk·expires_at"]
    R --> Q["승인 대기열"]
    Q --> H["사람 검토"]
    H -->|approve| E["실행"]
    H -->|reject| X["취소·기록"]
    H -->|edit| E2["수정 후 실행"]
```

## 예시
```json
{
  "id": "req-2026-12-11-007",
  "action": "고객 #4412에게 50만 원 환불 실행",
  "reason": "배송 지연 14일 초과, 정책 4조 해당",
  "risk": {"level": "high", "why": "금전 이동, 취소 불가"},
  "evidence": ["ticket/88213", "order/55120"],
  "options": ["approve", "reject", "edit"],
  "expires_at": "2026-12-12T09:00:00+09:00",
  "default_on_expiry": "reject"
}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 승인 요청 레코드 | 대기열 한 건의 데이터 형식 |
| [승인 대기열](#approval-queue) | 레코드를 쌓아 처리하는 구조 |
| interrupt | 실행을 멈추는 메커니즘(LangGraph) |
| 감사 로그 | 결정 이후의 기록 |

## 더 읽을거리
- [LangGraph: Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — interrupt·resume·체크포인터 규칙(열어서 읽음)
