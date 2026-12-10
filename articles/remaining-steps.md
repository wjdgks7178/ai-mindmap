# RemainingSteps

> 한도에 닿기 전에 **남은 슈퍼스텝 수를 상태로 읽어** 마무리 경로로 우회하게 해 주는 Python 전용 관리 값.

## 쉽게 말하면
마라톤 급수대 표지판처럼 "남은 거리"를 알려 줘서 마지막에 힘을 배분하게 한다.

## 자세히
(LangGraph 제어 흐름 문서 직접 확인.)
- `from langgraph.managed.is_last_step import RemainingSteps`, 상태에 `remaining_steps: RemainingSteps`.
```python
def route_decision(state) -> Literal["reasoning_node", "fallback_node"]:
    return "fallback_node" if state["remaining_steps"] <= 2 else "reasoning_node"
```
- 폴백 노드가 "복잡도 한도 도달, 최선의 답 제공" 같은 메시지를 상태에 쓰고 `END`로 간다. 예시는 명시적 부분 결과가 아니라 **최선 노력 메시지**다.
- 노드는 `config["metadata"]["langgraph_step"]`로 현재 단계도 읽을 수 있다.
- **선제적(RemainingSteps)** vs **사후적(GraphRecursionError)**: 선제는 그래프 안에서 조건부 라우팅으로 계속 진행, 사후는 밖에서 try/except로 중단.

## 그림으로 보기
```mermaid
flowchart TD
  R["reasoning_node"] --> D{"remaining_steps &lt;= 2?"}
  D -->|예| F["fallback_node → END"]
  D -->|아니오| R
```

## 예시
recursion_limit=10으로 호출하면 8번째 이후 폴백으로 빠진다(문서 예 기준 설명).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 선제 처리 | 한도 전 감지, 계속 진행 |
| 사후 처리 | 한도 후 예외, 중단 |

## 더 읽을거리
- [LangGraph: Control flow (graph-api-control-flow)](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow.md) — 직접 읽음.
