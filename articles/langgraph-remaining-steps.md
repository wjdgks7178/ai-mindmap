# RemainingSteps

> LangGraph(Python 전용)의 관리 값(managed value). 상태에 `remaining_steps: RemainingSteps`를 선언하면 **재귀 한도까지 남은 슈퍼스텝 수**를 읽을 수 있어, 한도 직전에 마무리 경로로 보낼 수 있다.

## 쉽게 말하면
주차장 출구 앞 전광판의 "남은 시간 3분"과 같다. 루프를 돌다가 시간(스텝)이 얼마 안 남았음을 알면 새 일을 벌이지 않고 "지금까지 찾은 걸로 최선의 답"을 내고 나간다. 시간이 다 되어 차단기에 부딪히는(오류) 것보다 낫다.

## 자세히
(LangChain 공식 문서 Graph API · control-flow 기준)
- **재귀 한도**: 한 번의 실행에서 허용되는 슈퍼스텝 수. 넘으면 `GraphRecursionError`. 기본값은 버전 1.1.4 이상 10,007, 1.0.6~1.1.3은 10,000. `recursion_limit`은 config의 **최상위 키**(configurable 안이 아님)이며 `LANGGRAPH_DEFAULT_RECURSION_LIMIT` 환경변수로도 바꾼다.
- **RemainingSteps**: `from langgraph.managed.is_last_step import RemainingSteps`. State에 `remaining_steps: RemainingSteps` 필드를 두면 노드와 라우팅 함수가 `state["remaining_steps"]`로 읽는다. 직접 쓰는 값이 아니라 런타임이 채운다.
- **쓰는 법**: 조건부 간선의 라우팅 함수에서 `remaining_steps <= 2`이면 `fallback_node`로 보낸다. 문서 예시는 `recursion_limit=10`으로 호출.
- **스텝 세기**: 한 번의 슈퍼스텝이 한도에 1씩 쓰인다. 한 바퀴에 노드가 여러 개면 한 바퀴가 여러 스텝이다(문서의 예: 한도 4면 노드 4개 순환은 한 바퀴만 허용).
- **언제 쓰나**: 종료 조건이 보장되지 않는 에이전트 루프(도구 호출 반복 등). 한도 직전 우아한 종료를 그래프 안에서 처리.
- **한계**: Python 전용. 오류를 완전히 막는 장치는 아니므로 바깥에서 [GraphRecursionError](#graph-recursion-error-handling)도 같이 잡아 두는 것이 안전.

## 그림으로 보기
```mermaid
flowchart LR
    S(["시작"]) --> R["reasoning_node"]
    R --> D{"remaining_steps ≤ 2 ?"}
    D -->|아니오| R
    D -->|예| F["fallback_node<br/>최선의 답으로 마무리"]
    F --> E(["끝"])
```

## 예시
```python
class State(TypedDict):
    messages: Annotated[list, operator.add]
    remaining_steps: RemainingSteps

def route(state) -> Literal["reasoning_node","fallback_node"]:
    return "fallback_node" if state["remaining_steps"] <= 2 else "reasoning_node"

graph.invoke({"messages": []}, {"recursion_limit": 10})
```
리서치 에이전트가 검색을 계속 반복할 때, 스텝이 거의 남지 않으면 모은 자료로 요약만 하게 만든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RemainingSteps | 그래프 **안**에서 미리 대응 |
| [GraphRecursionError 처리](#graph-recursion-error-handling) | 실행이 멈춘 **뒤** 바깥에서 대응 |
| [langgraph_step](#langgraph-step-counter) | 현재 몇 번째 스텝인지(증가하는 값) |
| [LangGraph 재귀 한도](#langgraph-recursion-limit) | 이 모든 것의 상한 설정 |

## 더 읽을거리
- [LangGraph Graph API 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — 재귀 한도 기본값·설정(열어서 읽음)
- [LangGraph control-flow 문서](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow.md) — RemainingSteps 예제 코드(열어서 읽음)
