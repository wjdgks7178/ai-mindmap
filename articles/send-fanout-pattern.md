# Send 팬아웃 패턴

> `Send`는 **조건부 간선에서 같은 노드를 서로 다른 입력으로 여러 번 호출**하게 하는 LangGraph 도구다. 입력 개수가 실행 시점에야 정해지는 map-reduce 작업(문서 N개 요약, 항목별 검증)에 쓰고, 결과는 **리듀서**로 합친다.

## 쉽게 말하면
시험지 100장을 채점할 때 "채점자 1명이 100장"이 아니라 "한 장씩 채점 담당에게 나눠 주고 점수를 모아 합산"하는 방식이다. 몇 장이 올지는 그날 정해지므로 담당 수를 미리 못 박지 않고 도착한 만큼 나눠 준다.

## 자세히
(LangGraph 1.3.3으로 이 루틴이 직접 실행했다. super-step 개념은 공식 문서 "Graph API"를 직접 읽은 내용을 따랐다.)
- **구성(직접 실행)**: 부모 상태 `{items, out(리듀서 operator.add)}`. 시작 조건부 간선 함수가 `items`의 원소마다 `Send("sub", {"item": i, ...})`를 담은 목록을 반환한다. `sub` 노드가 각 입력을 처리하고(`item×10`) 결과를 `out`에 낸다.
- **결과**: `items=[1,2,3]` → `out=[10,20,30]`. 부모 체크포인트 이력에서 중간 지점의 `next`가 **`('sub','sub','sub')`** — 3개의 같은 이름 작업이 **한 super-step**에 있었다.
- **핵심 포인트**
  1. **개수는 런타임에 결정**된다(`items` 길이만큼). 정적 간선으로는 만들 수 없는 구조다.
  2. 각 작업은 **자기 입력(Send의 페이로드)** 을 받는다. 부모 상태 전체가 아니라 Send가 넘긴 값만 본다(실험에서 서브 입력 `{"item": i}`).
  3. 결과를 합칠 키에는 **리듀서**가 필요하다(같은 키에 여러 값이 쓰이므로, [병렬 노드 상태](#parallel-nodes-same-state)).
  4. 동시에 도는 작업 수는 `max_concurrency`로 제한할 수 있다([팬아웃 동시성 한도](#fanout-concurrency-limit): 8작업이 기본 0.21초, 동시성 1이면 1.61초).
  5. 같은 이름의 작업은 **task id**로 구분된다([병렬 호출과 네임스페이스](#subgraph-parallel-namespace)).
- **쓰는 법(일반 원칙)**: 팬아웃 → 처리 → **수집(reduce) 노드**로 이어 정리 결과를 만든다. 입력이 0개일 때 다음 노드가 실행되지 않는 경우를 대비해 빈 목록 처리를 확인한다(이 글에서 직접 실험하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  S["START"] --> F{"조건부 간선 fan()"}
  F -- "Send(item=1)" --> W1["work"]
  F -- "Send(item=2)" --> W2["work"]
  F -- "Send(item=3)" --> W3["work"]
  W1 --> R["리듀서로 out 합치기"]
  W2 --> R
  W3 --> R
```
```mermaid
flowchart TD
  I["items 길이 N(런타임)"] --> N["작업 N개 생성"]
  N --> M["max_concurrency로 동시 실행 수 제한"]
```

## 예시
```python
from langgraph.types import Send
def fan(s):
    return [Send("work", {"item": i}) for i in s["items"]]
g.add_conditional_edges(START, fan, ["work"])
```
- 활용: 문서 목록을 받아 문서마다 요약 노드를 병렬 호출하고 요약 목록을 모아 최종 보고서 노드로 넘긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정적 간선 병렬 | 노드 수가 그래프 정의 시점에 고정 |
| `Send` 팬아웃 | 개수가 실행 시점에 결정, 입력이 각각 다름 |
| [병렬 노드 상태](#parallel-nodes-same-state) | 병렬 노드가 같은 입력을 보는 규칙 |
| [팬아웃 동시성 한도](#fanout-concurrency-limit) | 동시 실행 수 제한 |

## 더 읽을거리
- [Graph API — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — super-step과 병렬 노드(직접 읽음)
