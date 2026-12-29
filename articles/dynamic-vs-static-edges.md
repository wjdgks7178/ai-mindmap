# 동적·정적 엣지 혼용 주의

> LangGraph에서 한 노드에 **정적 엣지(`add_edge`)와 동적 이동(`Command(goto=...)`)을 함께 걸면 둘 다 실행**된다. "Command가 정적 엣지를 대체한다"고 오해하면 의도하지 않은 노드가 추가로 돈다.

## 쉽게 말하면
네비게이션이 "다음 교차로에서 우회전"(Command)이라고 안내하는데, 도로에 이미 "직진 표지판"(정적 엣지)이 박혀 있으면 차가 두 길로 동시에 간다고 상상하면 된다. 길 안내는 하나만 쓰는 편이 안전하다.

## 자세히
(확인: 이 루틴에서 `langgraph` 1.3.6(Python 3.13, 격리 venv)을 직접 설치해 실행. LLM 호출 없음. 이전 글 [Command: goto와 update](#command-goto-update)의 경고를 다른 구성으로 재확인. 2026-12-29.)
- **실험 B (둘 다 있음)**: 노드 `router`가 `Command(update=..., goto="b")`를 반환하고, 별도로 `add_edge("router","c")`가 있을 때 로그는 `['router','b','c']`. **b와 c가 모두 실행**됐다.
- **실험 C (Command만)**: 정적 엣지를 지우면 `['router','b']`로 b만 실행됐다.
- **그림(draw_mermaid)**: `destinations=("b","c")`를 노드에 알려 주면 `router -.-> b; router -.-> c;`처럼 **점선(동적 엣지)**으로 표시된다. 점선은 "가능한 목적지"이고 실제로는 Command가 고른 쪽만 간다. 정적 엣지는 실선이다.
- **원칙**: 한 노드의 다음 단계는 ① 정적 엣지, ② 조건부 엣지, ③ Command 중 **한 방식으로 일관되게** 정한다. 갱신과 이동이 함께 필요하면 Command만 쓰고 그 노드에서 나가는 `add_edge`를 지운다.
- **디버깅 신호**: 예상보다 노드가 하나 더 돌면 같은 노드에서 나가는 정적 엣지가 남아 있는지 `get_graph().draw_mermaid()`로 확인한다.
- **타입 힌트**: `Command[Literal["b","c"]]`로 반환형을 쓰면 `destinations`를 따로 주지 않아도 시각화에 동적 엣지가 그려진다(이전 글 참조).

## 그림으로 보기
```mermaid
flowchart LR
  R["router"] -->|"정적 엣지"| C["c"]
  R -.->|"Command goto=b"| B["b"]
  B --> E["END"]
  C --> E
  note1["결과: b, c 둘 다 실행"] -.-> R
```
```mermaid
flowchart TD
  X["한 노드의 다음 단계 정하기"] --> A["정적 엣지만"]
  X --> B["조건부 엣지만"]
  X --> C["Command만"]
  A -.->|"섞으면 중복 실행 위험"| Z["하나만 고르기"]
  B -.-> Z
  C -.-> Z
```

## 예시
```python
gb.add_node("router", router, destinations=("b","c"))
gb.add_edge("router", "c")   # 이 줄 때문에 c도 실행됨
```
결과 `{'log': ['router','b','c']}`. 줄을 지우면 `{'log': ['router','b']}`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정적 엣지 | 항상 실행되는 고정 경로(실선) |
| 동적 엣지(Command) | 실행 중에 고르는 경로(점선) |
| 조건부 엣지 | 함수가 다음 노드를 반환 |
| [Command.PARENT](#command-parent-graph) | 부모 그래프로 이동하는 Command |

## 더 읽을거리
- [LangGraph 문서](https://langchain-ai.github.io/langgraph/) — Command와 엣지 개념(일부 페이지는 열리지 않았고, 동작은 직접 실행으로 검증).
