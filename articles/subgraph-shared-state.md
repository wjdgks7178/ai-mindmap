# 서브그래프와 공유 상태

> 부모 그래프와 서브그래프가 **같은 상태 키를 공유하면**, 컴파일된 서브그래프를 `add_node`에 그대로 넣어 하나의 노드처럼 쓸 수 있다. 입출력 변환용 래퍼가 필요 없다.

## 쉽게 말하면
본사와 지사가 같은 양식(같은 칸 이름)의 서류를 쓰면 통역이 필요 없다. 서류를 그대로 넘기고 그대로 돌려받으면 된다. 서브그래프가 부모와 키 이름을 맞춰 두면 같은 방식으로 이어 붙는다.

## 자세히
(LangGraph "Use subgraphs" 공식 문서 직접 읽음, 2026-12-11.)
- **방식**: 서브그래프는 부모의 공유 키를 읽고 쓴다. 코드: `builder.add_node("node_1", subgraph)`. 문서는 이를 "상태 키를 공유할 때 래퍼가 필요 없다"고 설명한다.
- **키 공유의 의미**: 부모 상태의 키 가운데 서브그래프 스키마에도 있는 키가 서브그래프의 입력과 출력이 된다. 서브그래프가 갱신한 키는 부모 상태로 병합되고(리듀서 규칙 적용), 서브그래프만 쓰는 내부 키는 부모에게 보이지 않는다(일반 동작 설명, 세부는 문서·버전 확인).
- **장점**: 코드가 짧고, 같은 `messages` 키를 공유해 **대화 이력이 이어지는** 멀티에이전트에 적합하다. 서브그래프 스트리밍(`subgraphs=True`)·인터럽트 전파·체크포인터 설정은 래퍼 방식과 같다.
- **단점**: 공유 키가 많을수록 서브그래프와 부모가 **강하게 결합**한다. 키 이름이나 리듀서(예: `add_messages`)를 바꾸면 양쪽에 영향이 간다. 에이전트마다 **비공개 이력**이 필요하면 공유 대신 [래퍼 노드](#subgraph-wrapper-node)로 분리한다.
- **선택 기준**: 키 공유 OK·결합 허용 → `add_node(subgraph)`; 독립성·비공개·스키마 다름 → 래퍼 노드.
- **체크포인터**: 서브그래프 `.compile(checkpointer=…)`가 `None`이면 부모의 체크포인터를 상속해 호출마다 새로 시작하고, `True`면 같은 스레드에서 상태가 누적된다. 부모에는 체크포인터가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  P["부모 상태<br/>messages, plan"] --> N["서브그래프 노드<br/>add_node"]
  N --> P2["갱신된 messages 병합"]
```
```mermaid
flowchart TD
  K{"상태 키를 공유하나?"}
  K -->|"예"| A["add_node에 직접"]
  K -->|"아니오"| B["래퍼 노드로 변환"]
```

## 예시
```python
builder = StateGraph(ParentState)         # ParentState에 messages 키 존재
builder.add_node("research", research_subgraph)  # research_subgraph도 messages 키 사용
builder.add_edge(START, "research")
```
- 리서치 서브그래프와 작성 서브그래프가 같은 `messages`를 이어 쓰는 파이프라인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 공유 상태 서브그래프 | 키 공유, 직접 추가, 결합도 높음 |
| [래퍼 노드](#subgraph-wrapper-node) | 키 불일치, 변환, 결합도 낮음 |
| 도구로서의 서브에이전트 | 도구 호출로 불러 실행. `get_state(subgraphs=True)` 조회 제한 |
| [인터페이스 계약](#subgraph-interface-contract) | 결합을 줄이는 입출력 약속 |

## 더 읽을거리
- [LangGraph: Use subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs) — 공유 키 방식 코드, 직접 읽음.
