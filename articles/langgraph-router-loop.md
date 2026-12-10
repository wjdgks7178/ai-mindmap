# LangGraph 루프 만들기

> LangGraph에서 **루프는 "노드 → 조건부 간선 → (계속이면) 이전 노드로 되돌아감, (끝이면) `END`"** 구조로 만든다. 수정→재검사를 반복하는 에이전트·ReAct 패턴의 기본형이다.

## 쉽게 말하면
작문 숙제를 쓰고(노드 a) 선생님이 "아직 부족하면 다시 고쳐 와라"(조건) 하면 b로 돌아가 고치고, "통과"면 제출(END)하는 반복이다. 몇 번 돌지는 조건이 정하고, 안전장치로 최대 횟수를 둔다.

## 자세히
(LangGraph 공식 Graph API 제어 흐름 문서 직접 확인, 2026-12-10.)
- **기본 루프**: 상태에 `aggregate: Annotated[list, operator.add]`처럼 **리듀서로 누적**되는 필드를 두고, 노드 a와 b가 각각 값을 덧붙인다. 간선: `START→a`, `a→(조건부)→b 또는 END`, `b→a`. 라우팅 함수는 `len(state["aggregate"]) < 7`이면 `"b"`, 아니면 `END`를 반환한다.
- **ReAct와의 대응**: 문서는 이 구조가 노드 a=도구 호출 모델, 노드 b=도구인 ReAct 에이전트와 비슷하다고 설명한다. 종료 조건이 충족될 때까지 a와 b가 번갈아 실행된다.
- **종료가 보장되지 않을 때**: 그래프의 [recursion_limit](#langgraph-recursion-limit)을 설정한다. 초과 시 `GraphRecursionError`가 발생하고 `try/except`로 처리한다. 문서 예: 한도 4로 실행하면 A·B·A·B·A까지 돌고 오류.
- **확장 예(가지가 있는 루프)**: a 다음 b, b에서 c와 d로 **병렬 분기**, 다시 a로 돌아온다. `add_edge(["c","d"], "a")`의 **리스트형 간선은 c와 d가 모두 끝나길 기다린** 뒤 a로 간다. 한 바퀴가 super-step 4개(A, B, C·D 동시, 다시 A로)라 한도를 4로 주면 한 바퀴만 돈다.
- **한도 직전 대응**: 노드가 `config["metadata"]["langgraph_step"]`으로 현재 step을 읽거나, Python 전용 관리 값 `RemainingSteps`로 남은 step이 적을 때 마무리 경로로 보낼 수 있다.
- **설계 팁(일반)**: ① 종료 조건을 상태 값(점수, 시도 횟수)으로 명시 ② 루프마다 상태가 커지는 것([컨텍스트 증가](#context-growth-in-loops)) 관리 ③ 최대 반복을 별도 상태 카운터로도 둠.

## 그림으로 보기
```mermaid
flowchart LR
  S["START"] --> A["a: 작성·호출"]
  A --> R{"route(state)"}
  R -->|"계속"| B["b: 수정·도구"]
  B --> A
  R -->|"종료"| E["END"]
```
```mermaid
flowchart TD
  A["a"] --> B["b"]
  B --> C["c"]
  B --> D["d"]
  C --> J["둘 다 끝나면"]
  D --> J
  J --> A
```

## 예시
```python
def route(state) -> Literal["b", END]:
    return "b" if len(state["aggregate"]) < 7 else END
builder.add_edge(START, "a")
builder.add_conditional_edges("a", route)
builder.add_edge("b", "a")
```
글쓰기 에이전트: a=초안 작성, b=품질 점검 후 수정 지시, 점수 0.9 이상이거나 시도 5회면 `END`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 루프 | 이전 노드로 되돌아가는 구조 |
| [조건부 간선](#langgraph-conditional-edges) | 다음 노드를 함수로 정하는 간선, 루프의 분기점 |
| [END](#langgraph-end-node) | 정상 종료 표시 |
| [recursion_limit](#langgraph-recursion-limit) | 루프가 끝나지 않을 때의 안전망 |

## 더 읽을거리
- [LangGraph 제어 흐름](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow) — 루프·재귀 한도·RemainingSteps, 직접 읽음.
