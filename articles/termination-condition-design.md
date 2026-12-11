# 루프 종료 조건 설계

> 루프 종료 조건 설계는 LangGraph의 반복 구조(생성→평가→재시도, 모델→도구→모델)가 **언제 끝나는지를 상태 값(점수·시도 횟수·플래그)으로 명시**하는 일이다. 종료 조건이 없으면 `recursion_limit`에 걸려 오류로 끝난다.

## 쉽게 말하면
"맛있을 때까지 간을 본다"는 요리 지시는 위험하다. 입맛이 까다로우면 영원히 끝나지 않는다. "맛이 합격이거나, 5번 봤으면 끝"처럼 **합격 기준과 횟수 상한**을 둘 다 적어 두어야 한다.

## 자세히
(LangGraph 'Workflows & agents'·Graph API 문서 직접 읽음, 동작은 langgraph 1.3.2에서 직접 실행해 확인, 2026-12-11.)
- **문서의 두 예**
  1. **도구 호출 루프**: 모델 노드 `llm_call` → 조건부 간선 `should_continue`가 마지막 메시지에 `tool_calls`가 있으면 `tool_node`, 없으면 `END`. 종료 조건은 "모델이 더 이상 도구를 요청하지 않음".
  2. **평가자-최적화자**: 생성 노드가 만들고 평가 노드가 구조화 출력으로 등급(`funny`/`not funny`)과 피드백을 낸다. `route_joke`가 합격이면 `END`, 불합격이면 피드백과 함께 생성 노드로 되돌린다. 종료 조건은 "합격 등급".
- **종료 조건 3종 세트(설계 원칙)**: ① **성공 조건**(점수가 기준 이상, 검사 통과) ② **시도 횟수 상한**(`n >= 5`) ③ **안전망**(`recursion_limit`). 성공 조건만 두면 영원히 불합격하는 경우를 막지 못한다.
- **직접 실행한 예**: 상태 `{n, score}`, 매 반복 `n+1`, `score+3`. 라우터 `if score>=10 or n>=5: END`. 결과 `{'n': 4, 'score': 12}` — 점수 기준으로 네 번째에 종료. 종료 조건이 없는 라우터(항상 `work`)로 `recursion_limit=6`을 주면 `GraphRecursionError: Recursion limit of 6 reached without hitting a stop condition`.
- **기본 한도(문서)**: 버전 1.1.4부터 기본 10,007 슈퍼스텝(1.0.6~1.1.3은 10,000). 초과하면 `GraphRecursionError`. `recursion_limit`은 config의 최상위 키로 넘기고(`configurable` 아래가 아님) 환경 변수 `LANGGRAPH_DEFAULT_RECURSION_LIMIT`로 기본값을 바꿀 수 있다. 병렬 노드는 한 슈퍼스텝을 공유한다.
- **설계 팁**: 상태에 `attempts`, `score`, `done` 같은 **명시적 필드**를 둔다. 피드백을 다음 시도 프롬프트에 넣어 같은 실수를 반복하지 않게 한다. 상한에 도달했을 때 "최선 결과 반환/사람에게 이관" 같은 **정상 종료 경로**를 둔다([반복 횟수 카운터](#loop-iteration-counter)).

## 그림으로 보기
```mermaid
flowchart TD
  G["생성"] --> E["평가"]
  E --> R{"종료 조건?"}
  R -->|"합격"| END1["종료: 성공"]
  R -->|"시도 5회 도달"| END2["종료: 최선 결과 반환"]
  R -->|"불합격·남음"| G
```
```mermaid
flowchart LR
  A["성공 조건"] --> C["종료 판단"]
  B["시도 상한"] --> C
  D["recursion_limit 안전망"] --> C
```

## 예시
```python
def route(state) -> Literal["work", "__end__"]:
    if state["score"] >= 10 or state["attempts"] >= 5:
        return END
    return "work"
```
- 보고서 초안 에이전트: 평가 점수 8/10 이상이거나 3회 수정하면 종료, 3회 후에도 미달이면 "검토 필요" 표시로 사람에게 전달.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 종료 조건 설계 | 정상적으로 끝나는 규칙을 직접 정함 |
| `recursion_limit` | 마지막 안전망, 초과 시 오류 |
| [반복 횟수 카운터](#loop-iteration-counter) | 시도 상한을 상태로 구현 |
| [ReAct 루프](#react-loop-mapping) | 도구 요청이 없을 때 종료되는 루프 |

## 더 읽을거리
- [LangGraph: Workflows & agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) — 도구 루프와 평가자-최적화자 종료 조건, 직접 읽음.
- [LangGraph: Graph API — Recursion limit](https://docs.langchain.com/oss/python/langgraph/graph-api) — 기본값·오류·설정, 직접 읽음.
