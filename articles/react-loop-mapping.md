# ReAct 루프와 그래프 대응

> ReAct(Reason + Act)는 **모델이 추론하고 → 도구를 부르고 → 결과를 보고 다시 추론하는** 반복 패턴이다. LangGraph에서는 이를 **모델 노드와 도구 노드가 번갈아 도는 그래프**로 그대로 표현한다.

## 쉽게 말하면
탐정이 단서를 보고 "다음엔 CCTV를 확인하자"(추론) → CCTV를 확인(행동) → 영상을 보고 다시 생각하는 과정을 되풀이하다 "범인은 이 사람"이라고 결론을 내린다. 그래프로 그리면 '생각 상자'와 '행동 상자'가 화살표로 오가는 모양이다.

## 자세히
(ReAct arXiv 2210.03629 초록, LangGraph 'Workflows & agents' 문서 직접 읽음. 그래프 동작은 langgraph 1.3.2에서 모의 모델로 직접 실행해 확인, 2026-12-11.)
- **ReAct 논문(Yao 외)**: 언어 모델이 추론 흔적과 과제별 행동을 **번갈아** 생성하게 한다. 추론은 계획을 세우고·점검하고·수정하며 예외 상황에서 회복하는 데 쓰이고, 행동은 지식 베이스나 환경에서 **외부 정보**를 가져온다. HotpotQA·FEVER에서 위키 API로 연쇄사고(CoT) 단독보다 환각과 오류 전파를 줄이고 궤적이 해석하기 쉽다고 보고한다. ALFWorld·WebShop에서는 모방·강화학습 방법보다 **절대 성공률이 각각 34%p, 10%p 높고** 문맥 속 예시가 1~2개면 충분했다고 주장한다.
- **LangGraph 대응(문서)**
  | ReAct 단계 | 그래프 요소 |
  |---|---|
  | 추론(+행동 결정) | `llm_call` 노드: 시스템 프롬프트+대화를 도구가 바인딩된 모델에 전달 |
  | 행동 | `tool_node`: 요청된 각 도구를 실행해 결과를 도구 메시지로 반환 |
  | 계속/종료 판단 | `should_continue` 조건부 간선: 마지막 메시지에 `tool_calls`가 있으면 `tool_node`, 없으면 `END` |
  | 관찰 후 다시 추론 | `tool_node → llm_call` 간선 |
- **배선 코드(문서)**: `add_edge(START, "llm_call")` → `add_conditional_edges("llm_call", should_continue, ["tool_node", END])` → `add_edge("tool_node", "llm_call")`.
- **직접 실행**: 첫 호출에서 도구 요청(`add(2,3)`)을 내고 두 번째 호출에서 "답은 5"를 내는 모의 모델로 돌리니 메시지 순서가 `Human → AI(도구 요청) → Tool → AI(최종)`, 모델 호출 2회였다. 도구 요청이 없으면 곧바로 `END`.
- **현대 모델과의 차이**: 원 논문은 "Thought/Action/Observation" 텍스트 형식을 프롬프트로 유도했지만, 지금은 모델이 **구조화된 도구 호출**을 직접 내므로 `tool_calls` 유무로 분기한다(일반 지식). 생각 블록(thinking)이 켜진 모델은 도구 호출 사이에 추론을 끼운다.
- **주의**: 이 루프는 모델이 도구를 계속 요청하면 끝나지 않으므로 [종료 조건](#termination-condition-design)과 [횟수 카운터](#loop-iteration-counter)를 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  S["START"] --> L["llm_call<br/>추론·도구 결정"]
  L --> C{"tool_calls 있나?"}
  C -->|"예"| T["tool_node<br/>행동 실행"]
  T -->|"관찰"| L
  C -->|"아니오"| E["END"]
```
```mermaid
sequenceDiagram
  participant M as 모델 노드
  participant T as 도구 노드
  M->>T: tool_calls: add(2,3)
  T-->>M: ToolMessage 5
  M->>M: 최종 답: 5
```

## 예시
- 질문: "회사 휴가 규정이 뭐야?" → 모델이 `search_docs` 도구 호출 → 결과를 보고 답변 → 도구 요청 없음 → 종료.
- 다단계: "A 도시 날씨 보고 우산 챙길지 추천" → `weather` 호출 → 결과로 판단 → 답변.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ReAct 루프 | 추론과 행동을 번갈아 반복 |
| 연쇄사고(CoT) | 추론만, 외부 행동 없음 |
| 평가자-최적화자 | 생성 결과를 평가해 재시도(도구 호출이 아님) |
| [종료 조건 설계](#termination-condition-design) | ReAct 루프가 끝나는 규칙 |

## 더 읽을거리
- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv 2210.03629)](https://arxiv.org/abs/2210.03629) — 원 논문, 초록 직접 읽음.
- [LangGraph: Workflows & agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) — `llm_call`·`tool_node` 배선, 직접 읽음.
