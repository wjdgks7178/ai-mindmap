# 스트리밍으로 마지막 상태 추적

> 그래프 실행이 한계(재귀 한도 등)로 예외를 내며 끝나도 **마지막으로 확인된 상태**를 쓸 수 있도록, `invoke` 대신 `stream`(예: `stream_mode="values"`)으로 단계마다 상태를 받아 변수에 보관해 두는 방법이다. 부분 결과를 사용자에게 보고하는 근거가 된다.

## 쉽게 말하면
마라톤에서 완주하지 못해도 구간 기록표가 있으면 "35km 지점까지 왔다"고 알릴 수 있다. 결승선에서만 기록하면 중간에 쓰러졌을 때 아무 기록이 없다. 스트리밍은 구간마다 기록을 남기는 일이다.

## 자세히 (LangGraph streaming·오류 문서 직접 읽음)
- **스트림 모드(문서)**: `values`는 **각 단계 뒤의 전체 상태**를, `updates`는 각 노드가 반환한 변화만(노드 이름 포함), `debug`는 체크포인트·태스크 이벤트까지 가장 많은 정보를 낸다. `checkpoints`·`tasks` 모드는 체크포인터가 필요하다.
- **재귀 한도 오류(문서)**: `GRAPH_RECURSION_LIMIT`은 최대 단계 수에 닿았다는 오류이며 흔한 원인은 무한 루프다.
- **마지막 상태 보관 패턴(이 지도의 정리, 문서가 직접 보여 주는 예시는 아님)**
  ```python
  last = None
  try:
      for chunk in graph.stream(inp, stream_mode="values", version="v2"):
          if chunk["type"] == "values":
              last = chunk["data"]          # 단계마다 최신 전체 상태 저장
  except Exception as e:                    # 예: GraphRecursionError
      report_partial(last, reason=str(e))   # 마지막 상태로 부분 결과 보고
  ```
  `invoke`는 예외가 나면 결과를 돌려주지 않지만, 스트림은 예외 전까지 받은 청크를 직접 보관할 수 있다.
- **쓰임**: ① 어디까지 진행됐는지(어떤 노드, 어떤 값) 사용자에게 설명 ② 일부 완료된 산출물 저장 ③ 디버깅을 위한 마지막 상태 로그. 체크포인터(영속 상태)를 쓰면 실행 후에도 상태를 조회·재개할 수 있다(문서에서 체크포인터가 `checkpoints`·`tasks` 모드에 필요하다고만 확인).
- **주의**: 마지막 상태는 *성공적으로 끝난 마지막 단계*의 값이다. 실패한 단계의 부분 출력은 없을 수 있다. 상태에 개인정보가 있으면 로그에 그대로 남기지 않는다([프롬프트 해시 참조](#prompt-hash-reference)). `version="v2"` 같은 인자는 문서 예시 기준이며 버전에 따라 다를 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  S["graph.stream(values)"] --> C1["단계1 상태"] --> C2["단계2 상태"] --> C3["단계 N 상태"]
  C3 --> L["변수 last에 보관"]
  S -.->|"한도 초과 예외"| E["예외 처리"]
  E --> R["last로 부분 결과 보고"]
```
```mermaid
flowchart TD
  I["invoke"] -->|"예외"| N["결과 없음"]
  T["stream + 보관"] -->|"예외"| P["마지막 상태 사용 가능"]
```

## 예시
- 리서치 에이전트가 25단계에서 한도로 중단 → `last["findings"]`에 쌓인 3건과 남은 작업 목록을 사용자에게 "여기까지 찾았고, 이어서 진행하려면 한도를 올리거나 범위를 줄이세요"로 보고.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| stream values | 단계별 전체 상태 |
| stream updates | 노드 변화량만 |
| 체크포인터 | 영속 저장, 재개 가능 |
| [부분 결과 보고 형식](#partial-result-report) | 마지막 상태를 어떻게 알릴지 |

## 더 읽을거리
- [LangGraph — Streaming](https://docs.langchain.com/oss/python/langgraph/streaming) — values·updates·debug 모드(직접 읽음).
- [LangGraph — GRAPH_RECURSION_LIMIT](https://docs.langchain.com/oss/python/langgraph/errors/GRAPH_RECURSION_LIMIT) — 한도 오류(직접 읽음).
