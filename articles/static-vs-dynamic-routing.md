# 정적 간선 vs 동적 라우팅

> LangGraph에서 노드 다음 경로를 **미리 못 박는 `add_edge`(정적)**와 **실행 중 결정하는 조건부 간선·`Command(goto=…)`(동적)**의 차이. 한 노드에서 둘을 섞으면 **두 경로가 모두 실행**될 수 있다.

## 쉽게 말하면
도로에 "무조건 우회전" 표지판(정적)이 있는데 내비게이션도 "직진하세요"(동적)라고 말한다고 하자. 사람이라면 하나를 고르겠지만 그래프는 둘 다 실행해 버린다. 노드마다 길 안내는 한 가지 방식만 쓴다.

## 자세히
(LangChain 공식 Graph API 문서 기준)
- **정적 간선**: `builder.add_edge("a", "b")` — a가 끝나면 항상 b. 구조가 눈에 보이고 시각화가 쉽다.
- **동적 라우팅**: 조건부 간선(`add_conditional_edges`)이나 노드가 `Command(goto="b", update={...})`를 반환. 상태를 보고 실행 중에 다음 노드를 정한다. 상태 갱신과 이동을 한 번에 한다.
- **문서의 경고(세 군데)**: ① 간선 절: "노드마다 정적 간선과 동적 라우팅 중 하나만 써라. 섞으면 두 경로가 모두 실행될 수 있다." ② 노드 반환 절: "`Command`는 동적 간선을 더한다. 같은 노드의 정적 간선은 **그대로 실행된다.** 한 노드에서 `Command` 라우팅과 `add_edge`를 섞지 마라." ③ 도구 반환 절: 도구에서 `goto`를 쓰면 동적 간선이고, 호출한 노드의 정적 간선이 여전히 실행되니 섞지 말라.
- **결과**: `add_edge("a","c")`가 있는 노드 a가 `Command(goto="b")`를 반환하면 b와 c가 모두 다음 스텝에 실행된다. 의도하지 않은 병렬 분기가 생겨 상태 충돌·중복 호출·비용 증가로 이어진다.
- **선택 기준**: 경로가 항상 같으면 정적, 상태·LLM 출력에 따라 갈리면 동적. 한 노드는 한 방식. 마지막 노드의 종료는 [END 노드](#langgraph-end-node)로 연결한다.
- 디버깅: 스텝별 실행 노드를 트레이스(LangSmith 등)로 보면 의도치 않게 두 노드가 같은 스텝에 실행됐는지 알 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    A["노드 a"] -->|"add_edge (정적)"| C["노드 c"]
    A -->|"Command(goto=b) (동적)"| B["노드 b"]
    C --> X["다음 스텝에 b와 c 모두 실행"]
    B --> X
```
```mermaid
flowchart LR
    A2["노드 a"] --> R{"상태 판단"}
    R -->|조건 1| B2["노드 b"]
    R -->|조건 2| C2["노드 c"]
```

## 예시
```python
# 나쁜 예: a에서 정적 + 동적 혼용
builder.add_edge("a", "c")
def a(state) -> Command[Literal["b"]]:
    return Command(goto="b", update={"x": 1})   # b와 c 모두 실행됨

# 좋은 예: 동적만 사용하고 c로 가는 경우도 goto로 처리
def a(state):
    return Command(goto="b" if state["ok"] else "c")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정적 간선 `add_edge` | 항상 같은 다음 노드 |
| 조건부 간선 | 함수가 다음 노드 이름을 반환 |
| `Command(goto)` | 노드가 상태 갱신과 이동을 함께 반환 |
| [LangGraph END 노드](#langgraph-end-node) | 실행을 끝내는 특수 목적지 |

## 더 읽을거리
- [LangGraph Graph API 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — 혼용 경고 문구(열어서 읽음)
