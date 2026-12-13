# 상태 갈래(분기)

> LangGraph에서 한 노드 뒤에 **여러 길이 동시에 갈라져 실행되고, 각자 쓴 결과가 같은 상태에 합쳐지는** 구조. 갈래마다 같은 상태 키에 쓰면 어떻게 합칠지(리듀서)를 정해 두어야 한다.

## 쉽게 말하면
조별 과제에서 세 명이 동시에 자료를 조사해 한 공유 문서에 적는다. 각자 덮어쓰면 마지막 사람 것만 남는다. 그래서 "각자 쓴 것을 목록에 이어 붙이기"라는 규칙을 먼저 정해 둬야 한다.

## 자세히
(LangGraph Graph API 공식 문서(docs.langchain.com)를 2026-12-13에 읽었다. 문서 구조는 버전에 따라 바뀔 수 있다.)
- **갈라지는 세 방법(문서)**: ① 한 노드에서 **나가는 엣지를 여러 개** 둔다. ② 라우팅 함수가 노드 이름의 **목록**을 돌려준다. ③ [`Send`](#langgraph-send-map-reduce)로 실행 시점에 개수가 정해지는 작업을 만든다.
- **슈퍼스텝(문서)**: 실행은 이산적인 super-step 단위로 진행된다. "병렬로 도는 노드는 같은 super-step을 공유한다." 한 노드의 여러 나가는 엣지가 가리키는 노드들은 다음 super-step에서 병렬로 실행된다. 모든 노드가 비활성이고 남은 메시지가 없으면 끝난다. → [슈퍼스텝](#langgraph-super-step)
- **합치기는 리듀서가 한다(문서)**: 리듀서가 없으면 업데이트가 이전 값을 **덮어쓴다**. `Annotated[list[str], operator.add]`처럼 리듀서를 붙이면 병렬 갈래의 결과를 목록 이어 붙이기로 합칠 수 있다. 문서는 "fan-in"이라는 용어는 쓰지 않지만 공유 키의 리듀서가 병렬 결과를 합치는 방법이라고 설명한다. 채팅 기록에는 제자리 수정이 가능한 `add_messages`를 쓰라고 한다. → [리듀서](#langgraph-reducer)
- **조건부 갈래**: `add_conditional_edges("node_a", routing_function)`처럼 상태를 보고 다음 노드를 정한다. 반환값은 노드 이름, `END`, 이름 목록(병렬 갈래), `Send` 객체 중 하나다. → [조건부 엣지](#langgraph-conditional-edges)
- **경고(문서)**: 한 노드에 대해 정적 엣지와 동적 라우팅(조건부 엣지·`Command`)을 **섞지 말 것**. 섞으면 두 경로가 모두 실행될 수 있다.
- **설계 요령(해석)**: 갈래가 같은 키를 쓰면 리듀서가 필수고, 서로 다른 키에 쓰면 충돌이 없다. 갈래별로 실패하면 전체가 어떻게 되는지(재시도·부분 성공)도 미리 정한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["계획 노드"] --> B["조사 A"]
  A --> C["조사 B"]
  A --> D["조사 C"]
  B --> M["공유 상태<br/>results 리스트 이어 붙이기"]
  C --> M
  D --> M
  M --> E["종합 노드"]
```
```mermaid
flowchart LR
  S["super-step 1: 계획"] --> S2["super-step 2: 세 갈래 병렬"] --> S3["super-step 3: 종합"]
```

## 예시
```python
from typing import Annotated
import operator
from typing_extensions import TypedDict

class State(TypedDict):
    topic: str
    results: Annotated[list[str], operator.add]   # 갈래 결과를 이어 붙임

graph.add_edge("plan", "research_a")
graph.add_edge("plan", "research_b")   # plan에서 두 갈래로 병렬 실행
```
- 교육 소재: 같은 질문을 세 관점(법무·재무·마케팅)으로 동시에 검토시키고 한 상태에 모아 요약하는 에이전트.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [조건부 엣지](#langgraph-conditional-edges) | 상태를 보고 어디로 갈지 정함. 이름 목록을 돌려주면 병렬 갈래가 됨 |
| [Send(맵-리듀스)](#langgraph-send-map-reduce) | 갈래 개수가 실행 때 정해질 때 |
| [리듀서](#langgraph-reducer) | 갈래 결과를 합치는 규칙 |
| [서브그래프](#langgraph-subgraph) | 그래프 안의 그래프. 갈래와 별개의 묶음 구조 |

## 더 읽을거리
- [LangGraph Graph API (공식 문서)](https://docs.langchain.com/oss/python/langgraph/graph-api) — 리듀서, 조건부 엣지, Send, super-step(직접 읽음).
