# Command: goto와 update

> LangGraph 노드가 반환값 하나로 "상태를 어떻게 바꿀지(update)"와 "다음에 어디로 갈지(goto)"를 함께 지정하는 `Command` 객체.

## 쉽게 말하면
택배 기사가 물건을 내려놓으면서(상태 갱신) 동시에 "다음 배송지는 B동"(이동 지시)이라고 메모를 남기는 것이다. 보통은 내려놓는 일과 다음 경로 결정을 따로 하지만, `Command`는 한 번에 한다.

## 자세히
(LangGraph 문서 「Graph API」와 `langgraph` 1.2.25를 이 루틴에서 직접 설치·실행해 확인)
- **매개변수(문서)**: `update`(일반 노드 반환처럼 상태 갱신), `goto`(다음 노드. 조건부 엣지처럼), `graph`(서브그래프에서 부모 그래프로 가는 `Command.PARENT`), `resume`(인터럽트 후 재개 값).
- **언제 쓰나(문서)**: 다음 단계가 같은 함수 안에서 한 작업에 따라 달라지고 갱신과 경로가 함께 필요할 때. 경로 결정만 필요하면 조건부 엣지를 권한다.
- **타입 힌트(문서)**: 반환형에 가능한 목적지를 `Command[Literal["a","b"]]`처럼 적으면 그래프 시각화에 엣지가 그려진다.
- **직접 실행**(Python 3.13 venv, langgraph 1.2.25): 노드 `check`가 `n`이 10보다 크면 `big`, 아니면 `small`로 `Command(update={"log": ...}, goto=...)`를 반환하는 그래프.
  - 입력 `{"n":42,"log":[]}` → `{'n': 42, 'log': ['check:big', 'big']}`
  - 입력 `{"n":3,"log":[]}` → `{'n': 3, 'log': ['check:small', 'small']}`
  - `draw_mermaid()` 출력에 `check -.-> big;`, `check -.-> small;`(점선 = 동적 엣지)가 나타났다. `Literal` 타입 힌트 덕분이다.
- **경고(문서)**: `Command`는 동적 엣지를 추가하며, 같은 노드에서 나가는 **정적 엣지(add_edge)는 그대로 실행된다.** 같은 노드에서 `Command` 라우팅과 `add_edge`를 함께 쓰지 말라고 한다. 내 실행에서는 `check`에서 나가는 정적 엣지를 두지 않았다.
- **재개(문서)**: `Command(resume=...)`는 `invoke()`/`stream()`에 입력으로 넘기는 유일한 패턴이며 일시정지된 `interrupt()`의 반환값이 된다. `Command(update=...)`만으로 대화를 이어 가면 START가 아니라 마지막 체크포인트에서 재개하므로, 새 턴은 일반 dict로 시작한다.
- 이 글의 코드 실행 환경은 격리 venv이며 LLM 호출은 없다.

## 그림으로 보기
```mermaid
flowchart LR
    S["START"] --> C["check 노드"] -.->|"goto=big"| B["big"]
    C -.->|"goto=small"| Sm["small"]
    B --> E["END"]
    Sm --> E
```

```mermaid
flowchart TB
    R["노드 반환"] --> U["update: 상태 갱신"]
    R --> G["goto: 다음 노드"]
```

## 예시
```python
def check(state) -> Command[Literal["big","small"]]:
    goto = "big" if state["n"] > 10 else "small"
    return Command(update={"log": state["log"]+[f"check:{goto}"]}, goto=goto)
```
- 에이전트가 도구 결과를 확인하고 상태에 기록한 뒤 "추가 조사"/"답변 작성" 중 하나로 보내는 분기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `Command(update, goto)` | 갱신과 이동을 한 번에 |
| 조건부 엣지 | 이동만 결정 |
| 일반 엣지 | 고정 이동 |
| `Command(resume=...)` | 인터럽트 후 재개 입력 |

## 더 읽을거리
- [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) — Command 설명과 경고
