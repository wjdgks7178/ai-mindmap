# 루프 원인 진단

> LangGraph에서 `GRAPH_RECURSION_LIMIT` 오류가 나면 그래프가 종료 조건에 닿지 못하고 한계 단계 수에 도달했다는 뜻이다. 한계를 올리기 전에 **어떤 노드가 어떤 순서로 반복됐는지**를 스트림으로 확인해 원인(종료 조건 결함, 도구 실패 반복)을 진단한다.

## 쉽게 말하면
엘리베이터가 계속 위아래로만 움직인다면 층 수를 더 늘리는 게 답이 아니다. 어느 층에서 왜 문이 열리지 않는지 먼저 본다. 반복 한도를 올리는 건 "더 오래 헤매게" 만들 뿐이다.

## 자세히 (LangGraph 공식 문서 직접 읽음)
- **오류의 뜻**: `GRAPH_RECURSION_LIMIT`은 `StateGraph`가 "중단 조건에 도달하기 전의 최대 단계 수"에 닿았다는 오류다. 흔한 원인은 **무한 루프**(예: a→b, b→a로 서로 라우팅). 복잡한 그래프는 버그 없이도 한계에 닿을 수 있다. 한계는 `graph.invoke(..., {"recursion_limit": 1000})`처럼 설정으로 올린다. 문서는 기본값을 명시하지 않았다.
- **문서의 권고**: 반복이 많을 것으로 예상하지 않는다면 *순환(cycle)을 의심*하고 로직의 무한 루프를 점검하라. 그래프가 복잡하다면 한계를 올려라.
- **스트림으로 진단(LangGraph streaming 문서, 직접 읽음)**: `stream_mode="updates"`는 각 노드가 반환한 상태 변화를 노드 이름과 함께 내보내 *단계마다 어떤 노드가 실행됐는지* 보여 준다. `values`는 단계마다 전체 상태, `debug`는 체크포인트·태스크 이벤트와 메타데이터까지 가장 많은 정보를 준다(`checkpoints`·`tasks` 모드는 체크포인터가 필요).
  ```python
  for chunk in graph.stream(inp, stream_mode="updates", version="v2"):
      if chunk["type"] == "updates":
          for node, state in chunk["data"].items():
              print(node, state)
  ```
- **원인 분류와 확인 포인트(이 지도의 진단 절차)**
  | 증상(스트림에서 보이는 것) | 가능한 원인 | 조치 |
  |---|---|---|
  | 두 노드가 번갈아 반복, 상태가 안 변함 | 라우팅 조건이 종료로 가지 않음 | 조건 함수 점검, END 경로 추가 |
  | 같은 도구 호출 노드 반복, 에러 상태 유지 | 도구 실패를 처리 못 함 | 실패 시 종료·대체 경로·재시도 상한 |
  | 상태가 조금씩 바뀌지만 목표 미달 | 종료 조건이 도달 불가 | 종료 기준 수정, 반복 횟수 필드 추가 |
  | 단계 수가 많지만 매번 진전 있음 | 정상적으로 긴 작업 | 한계 상향 |
- **예방**: 상태에 `iterations` 카운터를 두고 상한 도달 시 정상 종료 경로로 보낸다. 한계 상향은 *진단 뒤*의 마지막 수단.

## 그림으로 보기
```mermaid
flowchart TD
  E["GRAPH_RECURSION_LIMIT"] --> S["stream_mode='updates'로 노드 순서 관찰"]
  S --> Q{"상태가 변하는가?"}
  Q -->|"변하지 않음"| R["라우팅·종료 조건 결함"]
  Q -->|"에러 상태 반복"| T["도구 실패 처리 부재"]
  Q -->|"계속 진전"| L["정상적으로 긴 작업 → 한계 상향"]
```
```mermaid
flowchart LR
  A["노드 a"] --> B["노드 b"] --> A
  B -.->|"종료 경로 추가"| END["END"]
```

## 예시
- 에이전트가 검색 도구를 호출하고 실패 응답을 받은 뒤 다시 같은 도구를 호출하는 루프 → `updates` 스트림에서 `tools` 노드가 같은 에러를 반복 → 재시도 상한 3회와 실패 시 `final_answer` 노드로 보내는 조건을 추가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| recursion_limit 상향 | 증상 완화 |
| 루프 원인 진단 | 왜 안 끝나는지 확인 |
| 반복 카운터 | 상한 시 종료 경로로 유도 |
| [GRAPH_RECURSION_LIMIT](#graph-recursion-error) | 오류 자체 설명 |

## 더 읽을거리
- [LangGraph — GRAPH_RECURSION_LIMIT](https://docs.langchain.com/oss/python/langgraph/errors/GRAPH_RECURSION_LIMIT) — 원인·상향 방법(직접 읽음).
- [LangGraph — Streaming](https://docs.langchain.com/oss/python/langgraph/streaming) — updates·values·debug 모드(직접 읽음).
