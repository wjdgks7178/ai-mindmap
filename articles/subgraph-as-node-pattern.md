# 서브그래프를 노드로 연결하기

> 서브그래프를 **도구 안에서 호출하지 않고 부모 그래프의 노드로 직접 붙이면**, 부모에서 서브그래프의 상태를 조회하고 스트리밍하며 인터럽트도 이어 쓸 수 있다. 이것이 상태 조회가 되는 표준 연결 방식이다.

## 쉽게 말하면
부서를 회사 조직도에 정식으로 편입시키면 본사가 그 부서의 진행 상황을 볼 수 있다. 반대로 외부 업체에 도구처럼 일을 맡기면 결과만 돌아오고 내부 진행은 볼 수 없다.

## 자세히
(LangGraph 공식 문서 *Use subgraphs*, docs.langchain.com, 직접 읽음)
- **두 가지 연결 방식**
  1. **상태 스키마가 다를 때(공유 키 없음)**: 노드 **안에서** 서브그래프를 호출한다. 래퍼가 부모 상태를 서브그래프 입력으로 바꾸고 출력을 다시 부모 상태로 변환한다.
     ```python
     def call_subgraph(state: State):
         out = subgraph.invoke({"bar": state["foo"]})
         return {"foo": out["bar"]}
     builder.add_node("node_1", call_subgraph)
     ```
  2. **공유 상태 키가 있을 때**: 컴파일된 서브그래프를 `add_node`에 **직접** 넘긴다. 래퍼가 필요 없다.
     ```python
     builder.add_node("node_1", subgraph)
     ```
- **상태 조회**: `graph.get_state(config, subgraphs=True)`로 서브그래프 상태를 본다. **서브그래프를 노드로 추가했거나 노드 안에서 호출한 경우에만** 동작하고, **도구 안에서 호출한 서브그래프에는 동작하지 않는다**(문서). 상태 없는(stateless) 서브그래프는 체크포인트를 저장하지 않아 조회할 상태가 없다.
- **스트리밍**: `stream(..., subgraphs=True)`로 서브그래프 업데이트를 포함한다. 청크의 `ns`는 루트 그래프에서 `()`이고 서브그래프에서는 노드 ID가 담긴 튜플이다.
- **영속성**(서브그래프 `compile(checkpointer=...)`): `None`(기본) = 호출마다 새로 시작하지만 부모의 체크포인터를 상속해 `interrupt()`가 동작, `True` = 같은 스레드에서 상태가 누적, `False` = 무상태(인터럽트·내구 실행 불가). 이 기능들은 **부모 그래프에도 체크포인터**가 있어야 한다 → [서브그래프 체크포인터 모드](#subgraph-checkpointer-modes).
- **체크포인트 네임스페이스**: 서브그래프는 자기 체크포인트 네임스페이스를 관리하므로 부모가 상태 변화를 바로 못 볼 수 있다. 경계를 넘는 데이터는 공유 스토어를 쓴다(persistence 문서).
- **선택 요령(해석)**: 상태를 들여다보고 스트리밍하고 인터럽트를 이어 쓰려면 노드로 붙이고, 모델이 호출 여부를 결정하는 하위 에이전트라면 도구 방식(상태 조회는 포기) → [도구 안 서브그래프의 한계](#subgraph-in-tool-limit).

## 그림으로 보기
```mermaid
flowchart TD
    P["부모 그래프"] --> Q{"상태 스키마 공유?"}
    Q -->|"예"| D["add_node('n', subgraph) 직접"]
    Q -->|"아니오"| W["래퍼 노드: 입력·출력 변환"]
    D --> V["get_state(subgraphs=True)·stream(subgraphs=True) 가능"]
    W --> V
```
```mermaid
flowchart LR
    N["노드로 연결"] --> Y["상태 조회 O · 스트리밍 O"]
    T["도구 안에서 호출"] --> X["상태 조회 X"]
```

## 예시
- 리서치 부모 그래프에 "검색 서브그래프"를 `add_node("search", search_subgraph)`로 연결하고 `stream(subgraphs=True)`로 검색 단계의 중간 업데이트를 UI에 표시.
- 교육 포인트: "블랙박스 외주 vs 편입한 부서"의 투명성 차이.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 노드로 연결(직접) | 공유 키, 상태 조회·스트리밍 가능 |
| 래퍼 노드 안 호출 | 스키마가 다를 때 변환 필요 |
| 도구 안 호출 | 상태 조회 불가 |
| [Command.PARENT](#langgraph-parent-command) | 서브그래프에서 부모로 이동 |

## 더 읽을거리
- [Use subgraphs (LangGraph)](https://docs.langchain.com/oss/python/langgraph/use-subgraphs) — 연결 방식·상태 조회·영속성(직접 읽음).
- [Persistence (LangGraph)](https://docs.langchain.com/oss/python/langgraph/persistence) — 체크포인터 종류와 서브그래프 네임스페이스(직접 읽음).
