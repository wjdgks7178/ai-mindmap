# Command.PARENT와 서브그래프 이동

> LangGraph에서 **서브그래프 안의 노드가 부모 그래프의 다른 노드로 이동**하고 싶을 때, `Command`에 `graph=Command.PARENT`를 지정하는 방법.

## 쉽게 말하면
회사 부서(서브그래프) 안에서 일하던 직원이 "이 건은 우리 부서 일이 아니니 다른 부서(부모 그래프의 노드)로 넘깁니다"라고 상위 조직의 접수 창구에 업무를 넘기는 것이다.

## 자세히
(LangGraph 공식 문서 *Use Send and Command*, docs.langchain.com, 직접 읽음)
- **`Command`의 구성**: `update`(적용할 상태 변경), `goto`(다음에 실행할 노드), `graph`(`Command.PARENT`로 두면 서브그래프에서 **가장 가까운 부모 그래프**를 대상으로 함), `resume`(인터럽트 뒤 재개할 값 — 새 턴을 시작할 때는 `Command`가 아니라 일반 상태 업데이트를 쓴다).
- **공식 예시**
  ```python
  def my_node(state: State) -> Command[Literal["other_subgraph"]]:
      return Command(
          update={"foo": "bar"},
          goto="other_subgraph",      # 부모 그래프의 노드
          graph=Command.PARENT,
      )
  ```
- **리듀서 주의**: 서브그래프 노드가 **부모와 서브그래프 상태 스키마에 모두 있는 키**를 업데이트하면, 부모 쪽에 그 키의 **리듀서**가 있어야 한다([리듀서](#langgraph-reducer)).
- **타입 힌트**: 반환 타입에 `Command[Literal["목적지"]]`를 적어 두면 그래프 시각화가 경로를 인식하는 데 도움이 된다(공식 예시의 형태). 단, GitHub 이슈 #7653은 `Command(graph=Command.PARENT, goto=...)`로 이동하는 경로가 정적 시각화(`draw_mermaid()`·`draw_png()`)에서 끊겨 보인다고 보고한다(검색 결과로 확인, 이슈 본문은 읽지 않음). 버전에 따라 해결 여부가 다르니 확인한다.
- **언제 쓰나(해석)**: 서브그래프가 "내 책임 범위를 넘었다"고 판단해 부모의 에스컬레이션·다른 서브그래프·종료 노드로 제어를 넘길 때. 일반적인 흐름은 서브그래프를 노드로 끼우고 정상 종료하면 부모의 다음 엣지로 가는 것 → [서브그래프](#langgraph-subgraph).
- **Send와의 차이**: `Send`는 항목 수가 런타임에 정해질 때 같은 노드를 항목별로 병렬 실행하는 map-reduce용이고, 공유 키는 리듀서로 병합한다.
- **주의**: 부모 그래프에 목적지 노드가 실제로 존재해야 하고, 과도한 부모 이동은 흐름을 이해하기 어렵게 만든다 — 가능하면 서브그래프의 출력 상태와 부모의 조건부 엣지로 설계.

## 그림으로 보기
```mermaid
flowchart LR
    subgraph 부모 그래프
        A["노드 A"] --> SG["서브그래프"]
        SG --> B["노드 B (기본 다음)"]
        C["노드 other_subgraph"]
    end
    subgraph 서브그래프 내부
        N["my_node"]
    end
    N -->|"Command(goto, graph=PARENT)"| C
```
```mermaid
sequenceDiagram
    participant 서브노드
    participant 부모그래프
    서브노드->>부모그래프: Command(update, goto="other", graph=PARENT)
    부모그래프->>부모그래프: 상태 병합(리듀서) 후 other 실행
```

## 예시
- 고객지원 멀티에이전트: `billing` 서브그래프가 "환불 정책 밖의 요청"을 감지하면 `Command(goto="human_escalation", graph=Command.PARENT)`로 부모의 사람 에스컬레이션 노드로 이동 → [에스컬레이션 규칙](#escalation-rules).
- 교육 포인트: 도식으로 "부서 안 이동"과 "부서 밖으로 이관"을 구분.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `Command(goto=...)` | 같은 그래프 안에서 이동 |
| `graph=Command.PARENT` | 부모 그래프로 이동 |
| [조건부 엣지](#langgraph-conditional-edges) | 상태를 보고 정적으로 분기 |
| `Send` | 항목별 병렬 실행(map-reduce) |

## 더 읽을거리
- [Use Send and Command (LangGraph)](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command) — Command.PARENT 예시와 리듀서 주의(직접 읽음).
- [GitHub 이슈 #7653](https://github.com/langchain-ai/langgraph/issues/7653) — 시각화 제한 보고(검색 결과로 확인).
