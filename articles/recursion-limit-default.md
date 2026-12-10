# 재귀 한도 기본값

> LangGraph의 `recursion_limit` 기본값은 **1.1.4부터 10,007 슈퍼스텝**(1.0.6~1.1.3은 10,000)이며, 넘으면 `GraphRecursionError`가 난다.

## 쉽게 말하면
엘리베이터에 정원이 있듯이 한 번의 실행이 거칠 수 있는 단계 수에도 상한이 있다. 끝없는 루프를 막는 안전장치다.

## 자세히
(LangGraph Graph API 문서 직접 확인, 문서 기준 2026-12-10 확인.)
- 기본값: 1.1.4부터 **10,007**, 1.0.6~1.1.3은 10,000.
- 바꾸는 법: 환경 변수 `LANGGRAPH_DEFAULT_RECURSION_LIMIT` 또는 config 최상위 키 `recursion_limit`. **`configurable` 안에 넣으면 안 된다.**
- 초과 시 `GraphRecursionError`.
```python
graph.invoke(inputs, {"recursion_limit": 25})
```
- 종료 조건이 보장되지 않는 루프(에이전트)에서는 업무에 맞는 낮은 한도를 직접 정해 비용 폭주를 막는다(일반 원칙).

## 그림으로 보기
```mermaid
flowchart LR
  R["실행"] --> C{"슈퍼스텝 > 한도?"}
  C -->|예| E["GraphRecursionError"]
  C -->|아니오| N["계속"]
```

## 예시
에이전트 루프에 25를 주면 사고가 나도 25단계에서 멈춘다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| recursion_limit | 슈퍼스텝 상한 |
| 토큰·시간 한도 | 별도 안전장치 |

## 더 읽을거리
- [LangGraph: Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) — 직접 읽음.
