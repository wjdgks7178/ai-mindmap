# GraphRecursionError 처리

> LangGraph 실행이 재귀 한도(슈퍼스텝 상한)를 넘으면 발생하는 `GraphRecursionError`를 **그래프 바깥에서 잡아** 대체 응답·로그·재시도로 이어 주는 방법.

## 쉽게 말하면
엘리베이터가 최대 정원을 넘으면 알람이 울리고 멈춘다. 이 알람 소리(오류)를 듣고 "다른 엘리베이터로 안내" 방송을 하는 것이 오류 처리다. 이미 멈춘 뒤의 대응이라서, 멈추기 전에 알려 주는 [RemainingSteps](#langgraph-remaining-steps)와 짝으로 쓴다.

## 자세히
(LangChain 공식 control-flow 문서 기준)
- **발생 조건**: 한 번의 실행이 `recursion_limit`개의 슈퍼스텝을 넘길 때. 종료 조건이 보장되지 않는 루프(도구 호출을 반복하는 에이전트)에서 흔하다. 기본 한도는 1.1.4 이상 10,007.
- **잡는 법**: `from langgraph.errors import GraphRecursionError`로 가져와 `graph.invoke(...)`를 try/except로 감싼다. 문서 예시는 `{"recursion_limit": 4}`로 호출.
- **한 가지 주의**: 오류가 난 시점에 그래프는 멈춘 상태이므로 결과 값이 없다. 체크포인터를 쓰고 있다면 `thread_id`로 마지막 상태를 읽어 부분 결과를 쓸 수 있다(체크포인트 기능 일반 설명 — 이 부분은 문서 코드로 확인하지 않은 일반론).
- **처리 선택지**: ① 사용자에게 "복잡해서 중단" 메시지 ② 한도를 올려 재시도(무한 반복이 원인이면 의미 없음) ③ 로그·트레이스로 어느 노드가 반복되는지 분석 ④ 더 단순한 대체 경로 실행.
- **원인 진단**: 라우팅 조건이 영영 참이 안 되는지, 도구 오류가 되풀이되는지, 한도 자체가 너무 낮은지 본다. 한 바퀴에 노드가 여러 개면 스텝은 그만큼 더 쓰인다.
- **설계 원칙**: 안쪽(RemainingSteps)으로 우아하게, 바깥쪽(except)으로 안전망.

## 그림으로 보기
```mermaid
flowchart TB
    I["graph.invoke<br/>recursion_limit=N"] --> L{"스텝 ≤ N ?"}
    L -->|예| OK["정상 종료"]
    L -->|아니오| ERR["GraphRecursionError"]
    ERR --> H["except: 대체 응답·로그"]
```

## 예시
```python
from langgraph.errors import GraphRecursionError
try:
    result = graph.invoke({"aggregate": []}, {"recursion_limit": 4})
except GraphRecursionError:
    result = {"answer": "작업이 너무 길어져 중단했습니다. 질문을 나눠서 다시 시도해 주세요."}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [RemainingSteps](#langgraph-remaining-steps) | 안에서 사전 대응 |
| GraphRecursionError | 한도 초과 후 오류 |
| 일반 노드 예외 | 노드 코드의 오류. 재귀 한도와 무관 |
| [langgraph_step](#langgraph-step-counter) | 로그에 현재 스텝을 찍어 원인 분석 |

## 더 읽을거리
- [LangGraph control-flow 문서](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow.md) — 오류 처리 예제(열어서 읽음)
- [LangGraph Graph API 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — 재귀 한도 개념
