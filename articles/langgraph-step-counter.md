# langgraph_step 카운터

> LangGraph가 실행 중 config의 `metadata`에 넣어 주는 **현재 슈퍼스텝 번호**. 노드 안에서 `config["metadata"]["langgraph_step"]`로 읽어 로깅·한도 대비 로직에 쓴다.

## 쉽게 말하면
마라톤 코스의 킬로미터 표지판이다. 달리는 중에 "지금 몇 km"인지 알면 페이스를 조절하거나 결승선이 가까운지 판단할 수 있다. 그래프가 지금 몇 번째 스텝인지 알려 주는 표지판이 `langgraph_step`이다.

## 자세히
(LangChain 공식 control-flow 문서 기준)
- **읽는 법**: 노드 함수가 `config: RunnableConfig` 인자를 받으면 `config["metadata"]["langgraph_step"]`으로 현재 스텝을 얻는다. 문서 예제는 `print(f"Currently on step: {current_step}")`.
- **용도**: 스텝별 로깅·트레이싱, 특정 스텝 이후 동작 변경, 한도에 가까워졌을 때의 사전 대응. 한도 값(`recursion_limit`)도 config에서 읽을 수 있어 `limit - current_step`으로 남은 양을 직접 계산할 수 있다(이 계산식은 일반적 파생이며 문서 예제는 아님).
- **RemainingSteps와 차이**: RemainingSteps는 State 필드로 선언하는 Python 전용 관리 값으로 "남은 수"를 준다. `langgraph_step`은 "지나온 수"이며 메타데이터에서 읽는다.
- **스텝의 정의**: 한 슈퍼스텝에서 병렬로 도는 노드들은 같은 스텝 번호를 공유한다. 한 바퀴에 노드가 여러 개면 스텝이 그만큼 늘어난다.
- **주의**: 메타데이터 키는 라이브러리 내부 규약이라 버전이 바뀌면 달라질 수 있다. 업그레이드 때 확인한다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant G as 그래프 런타임
    participant N as 노드
    G->>N: 실행 (metadata.langgraph_step = 3)
    N->>N: 로그 기록·분기 판단
    N-->>G: 상태 갱신 반환
    G->>N: 다음 스텝 (langgraph_step = 4)
```

## 예시
```python
from langchain_core.runnables import RunnableConfig

def my_node(state: dict, config: RunnableConfig) -> dict:
    step = config["metadata"]["langgraph_step"]
    print(f"Currently on step: {step}")
    return state
```
스텝 번호를 로그 라인 앞에 붙여 두면 "17번째 스텝에서 같은 도구를 또 호출했다" 같은 반복 원인을 빨리 찾는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| langgraph_step | 현재 스텝 번호(메타데이터) |
| [RemainingSteps](#langgraph-remaining-steps) | 한도까지 남은 수(State 필드) |
| [GraphRecursionError](#graph-recursion-error-handling) | 한도 초과 시 오류 |
| [재귀 한도](#langgraph-recursion-limit) | 허용 스텝의 상한 |

## 더 읽을거리
- [LangGraph control-flow 문서](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow.md) — langgraph_step 예제(열어서 읽음)
