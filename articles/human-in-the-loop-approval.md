# 사람 승인 단계

> AI 에이전트가 **돌이키기 어렵거나 위험한 행동(결제·계약·삭제·외부 전송)을 실행하기 전에 멈추고 사람의 승인·거절을 받는** 통제 지점. LangGraph에서는 `interrupt()`로 구현한다.

## 쉽게 말하면
회사에서 신입이 "500만 원 이상 지출은 팀장 결재"를 받는 것과 같다. 일은 신입이 다 준비하지만 마지막 도장은 사람이 찍는다. 에이전트가 똑똑해져도 **결재선은 위험이 큰 곳에 남긴다.**

## 자세히
(LangGraph 공식 문서 「Interrupts」를 직접 읽고 정리. 2027-01-01. 버전은 문서 기준이며 API는 바뀔 수 있다.)
- **`interrupt(값)`**: 노드 안 어디서든 호출하면 그래프가 멈추고, 넘긴 JSON 직렬화 가능한 값이 호출자에게 '무엇을 기다리는지'로 전달된다. 조건부로 호출할 수 있다.
- **이어가기**: `graph.invoke(Command(resume=값), config=...)`로 다시 실행하면 그 값이 `interrupt()`의 반환값이 된다.
- **필수 조건**: 체크포인터(상태 저장소)와 `thread_id`. 운영에서는 재시작에도 남는 영속 체크포인터를 써야 한다. 메모리형은 재시작 시 사라진다.
- **승인/거절 예**: `decision = interrupt({"question":"진행할까요?","details":...})` 뒤 `Command(goto="proceed" if decision is True else "cancel")`. 응답 스키마가 없으면 값이 검증되지 않아 `"no"` 같은 문자열도 참(truthy)이므로 **`is True`로 정확히 비교**한다.
- **주의(문서의 규칙)**:
  - 재개하면 **노드가 처음부터 다시 실행**된다. interrupt 앞의 코드는 여러 번 돌아도 안전해야 한다(부작용은 interrupt 뒤에 두거나 멱등으로 만든다).
  - `interrupt()`를 맨 try/except로 감싸지 않는다(중단이 예외로 구현됨).
  - 한 노드에 interrupt가 여럿이면 **순서(인덱스)**로 매칭되므로 개수·순서를 고정한다.
  - `while True` 안에서 interrupt를 부르지 않는다(재개마다 앞 반복이 다시 실행됨).
  - `interrupt_before/after` 정적 중단점은 디버깅용이고 HITL에는 `interrupt()`를 쓴다.
- **설계 관점**: 모든 단계에 승인을 넣으면 사람이 도장만 찍게 되어 **승인 피로**가 생긴다. 위험 단계에만 넣는다([자율성 단계 선택](#autonomy-level-choice)).
- **Suleyman 시험과의 관계**: 현대판 튜링 테스트도 일부 결정 승인·계좌 개설·계약 서명은 사람이 한다고 본다([현대판 튜링 테스트](#modern-turing-test)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 에이전트(그래프)
  participant S as 체크포인터
  participant H as 사람
  A->>A: 위험 행동 직전 interrupt()
  A->>S: 상태 저장
  A-->>H: 승인 요청(내용·근거)
  H->>A: Command(resume=True/False)
  A->>S: 상태 복원
  A->>A: 승인이면 실행, 거절이면 취소
```
```mermaid
flowchart TD
  X["행동 요청"] --> R{"위험·되돌리기 어려운가"}
  R -->|"예"| I["사람 승인"]
  R -->|"아니오"| E["자동 실행 + 로그"]
  I -->|"승인"| E
  I -->|"거절"| C["취소·대안 제시"]
```

## 예시
- 환불 처리 에이전트: 5만 원 이하는 자동, 초과는 `interrupt`로 담당자 승인. 승인 화면에 고객 정보·근거·금액을 보여 준다.
- 코드 에이전트: 파일 읽기는 자동, `rm`·배포·외부 API 호출은 승인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사람 승인 단계 | 실행 직전 사람이 통과/거절 |
| [LangGraph interrupt](#langgraph-interrupt) | 승인 단계를 구현하는 방법 |
| [체크포인터](#checkpointer) | 중단 중 상태를 보관 |
| [자율성 단계 선택](#autonomy-level-choice) | 어디에 승인점을 둘지 정하는 원칙 |
| [승인 피로](#approval-fatigue) | 승인이 너무 잦아 형식화되는 문제 |

## 더 읽을거리
- [LangGraph — Interrupts (공식 문서)](https://docs.langchain.com/oss/python/langgraph/interrupts) — interrupt·resume·주의 규칙(직접 읽음).
