# Command.PARENT (서브그래프에서 부모로 이동)

> LangGraph에서 **서브그래프 안의 노드**가 `Command(graph=Command.PARENT, goto=..., update=...)`를 반환해, 자기 그래프가 아니라 **부모 그래프의 노드로** 점프하면서 부모 상태도 갱신하는 방법.

## 쉽게 말하면
지점(서브그래프) 직원이 본사(부모 그래프)의 감사팀에 직접 보고서를 올리는 것이다. 보통은 지점 일이 끝나야 본사로 돌아가지만, `Command.PARENT`를 쓰면 "지점 업무는 여기서 중단하고 본사 감사팀으로 바로 넘겨라"라고 지시할 수 있다.

## 자세히
(확인: 이 루틴에서 `langgraph` 1.3.6(Python 3.13, 격리 venv)을 직접 설치해 아래 코드를 실행. LLM 호출 없음. 2026-12-29.)
- **형태**: 서브그래프 노드가 `Command(update={...}, goto="부모의_노드", graph=Command.PARENT)`를 반환한다. `update`는 **부모 그래프 상태**의 채널에 반영되고, `goto`는 **부모 그래프에 있는 노드 이름**이어야 한다.
- **직접 실행한 결과**: 부모 그래프 `intro → sub → audit → END`에서 `sub` 안의 `child_work` 노드가 위 Command를 반환하게 했다. `sub`에서 나가는 정적 엣지를 두지 않은 경우 실행 순서는 `parent:intro → child:work → parent:audit`였다(로그 `['parent:intro', 'child:work', 'parent:audit']`). 즉 서브그래프의 정상 종료를 기다리지 않고 부모의 `audit`로 갔다.
- **상태 갱신 규칙**: 상태 필드에 리듀서(`Annotated[list, operator.add]`)가 있어야 서브·부모 양쪽 로그가 모인다. 서브그래프와 부모가 같은 키를 공유해야 `update`가 의미 있다(공유 스키마 사용).
- **함정 — 정적 엣지는 그대로 실행된다**: 같은 실험에서 `sub → never` 정적 엣지를 추가하자 `['parent:intro','child:work','parent:audit','parent:never']`처럼 **`audit`와 `never` 둘 다** 실행됐다. 노드가 `Command`로 이동을 지시해도 그 노드에서 나가는 정적 엣지는 별도로 작동한다. 자세한 내용은 [동적·정적 엣지 혼용 주의](#dynamic-vs-static-edges).
- **언제 쓰나**: 서브에이전트가 "내가 처리할 수 없으니 상위 감독자에게 넘긴다" 같은 에스컬레이션, 서브그래프가 예외 상황에서 부모의 오류 처리 노드로 점프할 때.

## 그림으로 보기
```mermaid
flowchart TD
  subgraph 부모["부모 그래프"]
    I["intro"] --> SUB["sub (서브그래프)"]
    A["audit"] --> E["END"]
  end
  subgraph 서브["서브그래프 내부"]
    CW["child_work"]
  end
  SUB --- CW
  CW -.->|"Command(goto=audit, graph=PARENT)"| A
```
```mermaid
sequenceDiagram
  participant 부모
  participant 서브
  부모->>서브: intro 후 sub 실행
  서브->>서브: child_work: log에 child:work 추가
  서브-->>부모: Command PARENT goto=audit
  부모->>부모: audit 실행 → END
```

## 예시
```python
from langgraph.types import Command

def child_work(state):
    return Command(update={"log": ["child:work"]},
                   goto="audit", graph=Command.PARENT)
```
검증 결과(1.3.6): `{'log': ['parent:intro', 'child:work', 'parent:audit']}`. 정적 엣지 `sub → never`를 추가하면 마지막에 `parent:never`도 붙는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `goto="x"` | 같은 그래프 안의 노드 x로 이동 |
| `graph=Command.PARENT` | 이동·갱신의 대상 그래프를 부모로 지정 |
| 서브그래프 정상 종료 | 서브그래프 END 후 부모 정적 엣지를 따름 |
| [Command: goto와 update](#command-goto-update) | 기본 개념 |

## 더 읽을거리
- [LangGraph 문서 — Graph API](https://langchain-ai.github.io/langgraph/) — Command 설명(문서 페이지 일부는 리다이렉트로 열리지 않았고, 실행 결과는 직접 검증).
