# 반복 횟수 카운터

> 반복 횟수 카운터는 그래프 **상태에 시도 횟수를 두고 한 바퀴마다 늘려**, `recursion_limit` 오류가 나기 전에 우리가 정한 지점에서 스스로 멈추게 하는 방법이다. LangGraph에는 남은 단계를 읽는 `RemainingSteps`도 있다.

## 쉽게 말하면
엘리베이터에 "최대 5층까지만 오름"이라는 자체 제한을 두는 것과 같다. 건물 전체 안전장치(recursion_limit)가 작동해 비상정지하기 전에, 우리 규칙으로 부드럽게 멈춘다.

## 자세히
(LangGraph Graph API 문서의 재귀 한도 설명을 직접 읽음. 카운터·`RemainingSteps` 동작은 langgraph 1.3.2에서 직접 실행해 확인, 2026-12-11.)
- **방법 1: 상태 카운터**: 상태에 `attempts: int`를 두고 작업 노드에서 `attempts + 1`을 반환, 라우터에서 `attempts >= N`이면 `END`. 문서가 말하는 도구/평가 루프의 종료 조건에 "횟수"를 더하는 것이다([종료 조건 설계](#termination-condition-design)).
  ```python
  def work(s): return {"n": s["n"] + 1, "score": s["score"] + 3}
  def route(s): return END if s["score"] >= 10 or s["n"] >= 5 else "work"
  ```
  결과 `{'n': 4, 'score': 12}` — 점수 기준으로 4번째에 종료(횟수 상한 5는 안전장치).
- **방법 2: `RemainingSteps`(관리 값)**: 상태 키에 타입 `RemainingSteps`를 선언하면 **남은 슈퍼스텝 수**를 읽을 수 있다. 직접 실행: 상태에 `remaining_steps: RemainingSteps`를 두고 `recursion_limit=7`로 호출, 라우터가 `remaining_steps <= 2`에서 `END` → `{'n': 5}`로 오류 없이 종료. (문서의 재귀 한도 절은 이 값을 설명하지 않고 별도 레시피로 연결만 한다.)
- **슈퍼스텝과 카운터의 차이**: `recursion_limit`은 **슈퍼스텝** 수(순차 노드는 각각 1, 병렬 노드는 한 슈퍼스텝 공유). 한 바퀴에 노드가 3개(`생성→평가→라우터`)면 한 바퀴가 3스텝 이상을 쓸 수 있으므로 "반복 5회"를 한도 5로 착각하지 말고 **스텝 수 = 바퀴 수 × 바퀴당 노드 수** 여유를 둔다.
- **한도 값**: 문서 기준 버전 1.1.4부터 기본 10,007 슈퍼스텝, 초과 시 `GraphRecursionError`. `recursion_limit`은 config 최상위 키로 넘긴다.
- **언제 무엇**: 업무 규칙("최대 3번 수정")은 상태 카운터, "한도 직전에 요약하고 마무리"는 `RemainingSteps`, 최후 안전망은 `recursion_limit`.
- **함정**: 카운터를 **반환하지 않으면** 증가하지 않아 무한 루프가 된다. 병렬 가지가 같은 카운터를 동시에 갱신하면 리듀서가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  S["상태 attempts=0"] --> W["작업 노드<br/>attempts+1"]
  W --> R{"attempts >= N<br/>또는 합격?"}
  R -->|"아니오"| W
  R -->|"예"| E["END"]
```
```mermaid
flowchart TD
  L["recursion_limit 7"] --> R1["남은 스텝 감소"]
  R1 --> C{"remaining_steps <= 2?"}
  C -->|"예"| M["마무리 후 종료"]
  C -->|"아니오"| W2["계속 작업"]
```

## 예시
- 자동 보고서 수정 에이전트: `revisions >= 3`이면 현재 최선 초안과 남은 문제 목록을 저장하고 종료.
- 한도 직전 요약: `remaining_steps <= 3`일 때 요약 노드로 분기해 지금까지의 결과를 정리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 상태 카운터 | 우리가 정한 횟수 규칙 |
| `RemainingSteps` | 남은 슈퍼스텝을 읽는 관리 값 |
| `recursion_limit` | 프레임워크 안전망, 초과 시 오류 |
| 타임아웃 | 시간 기준 중단. 별도로 필요할 수 있음 |

## 더 읽을거리
- [LangGraph: Graph API — Recursion limit](https://docs.langchain.com/oss/python/langgraph/graph-api) — 기본값·오류·슈퍼스텝 계산, 직접 읽음.
- [LangGraph: Workflows & agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) — 반복 루프 예시, 직접 읽음.
