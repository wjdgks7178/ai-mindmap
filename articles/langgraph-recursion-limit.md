# recursion_limit

> LangGraph의 `recursion_limit`은 **한 번의 실행이 거칠 수 있는 super-step 수의 상한**이다. 넘으면 `GraphRecursionError`가 발생해 끝나지 않는 루프를 막는다.

## 쉽게 말하면
엘리베이터의 "최대 탑승 인원"이 아니라 "최대 층 이동 횟수"를 정해 두는 것과 같다. 종료 조건이 제대로 걸려 있으면 한도에 닿지 않지만, 조건이 꼬여 위아래로 계속 오가면 안전장치가 멈춰 세운다.

## 자세히
(LangGraph 공식 Graph API·제어 흐름 문서 직접 확인, 2026-12-10.)
- 단위는 [super-step](#langgraph-super-step)이다. 병렬로 도는 노드는 한 super-step을 공유하고, 순서대로 도는 노드는 각자 super-step을 쓴다.
- 기본값: 버전 **1.1.4부터 10,007**, 1.0.6~1.1.3은 10,000. 환경 변수 `LANGGRAPH_DEFAULT_RECURSION_LIMIT`으로 바꾸거나, 호출 시 config 최상위에 `{"recursion_limit": N}`을 넘긴다. `configurable` 안이 아니다.
- 한도를 넘기면 `langgraph.errors.GraphRecursionError`. `try/except`로 잡아 처리한다.
- 설계 원칙: 한도는 **최후 안전망**이다. 먼저 [조건부 간선](#langgraph-conditional-edges)에 종료 조건(`return END`)을 넣고, 종료가 보장되지 않을 때만 낮은 한도를 건다. 한도 직전에 마무리 경로로 보내려면 `RemainingSteps`와 `langgraph_step`을 쓰는 방법이 문서에 있다.
- 문서 예시: `aggregate` 리스트가 7개 넘으면 `END`로 가는 a↔b 루프에 `recursion_limit: 4`를 주면 A·B·A·B·A까지 돈 뒤 오류가 난다. 이 구조는 ReAct 에이전트(a=도구 호출 모델, b=도구)와 같다.

## 그림으로 보기
```mermaid
flowchart LR
  S["START"] --> A["노드 a"]
  A -->|"조건: 계속"| B["노드 b"]
  B --> A
  A -->|"조건: 종료"| E["END"]
  A -.->|"super-step 초과"| X["GraphRecursionError"]
```
```mermaid
sequenceDiagram
  participant U as 호출자
  participant G as 그래프
  U->>G: invoke(입력, recursion_limit=4)
  G->>G: step 1 a, step 2 b, step 3 a, step 4 b
  G-->>U: GraphRecursionError
  U->>U: except로 잡아 대체 응답
```

## 예시
```python
from langgraph.errors import GraphRecursionError
try:
    graph.invoke({"aggregate": []}, {"recursion_limit": 25})
except GraphRecursionError:
    print("에이전트가 25단계 안에 끝내지 못함")
```
고객 문의 에이전트에 25를 걸어, 도구 호출이 끝없이 반복돼 비용이 새는 일을 막는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| recursion_limit | 한 실행의 super-step 총수 상한, 초과 시 오류 |
| 종료 조건 (`END`) | 정상 종료 경로, 먼저 설계할 것 |
| [재시도 정책](#retry-policy) | 노드 실패 시 재실행 횟수, 루프 횟수와 별개 |

## 더 읽을거리
- [LangGraph Graph API 개요](https://docs.langchain.com/oss/python/langgraph/graph-api) — Recursion limit 절, 직접 읽음.
- [LangGraph 제어 흐름](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow) — 루프 예시와 한도 설정 코드, 직접 읽음.
