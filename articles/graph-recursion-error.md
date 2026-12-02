# GraphRecursionError

> LangGraph 실행이 재귀 한도(`recursion_limit`)만큼의 슈퍼스텝을 돌고도 종료 조건에 닿지 못했을 때 발생하는 예외. 무한 루프를 끊어 주는 안전장치이면서, 잘 잡아 처리하면 상태를 보존해 이어서 실행할 수 있는 신호다.

## 쉽게 말하면
엘리베이터가 "정원 초과" 경고를 울리는 것과 비슷하다. 에이전트가 계속 도구를 부르며 맴돌 때 "이 이상은 안 된다"고 멈춰 세운다. 멈춘 이유를 알고 짐(상태)을 챙기면 한도를 늘려 다시 이어 갈 수도 있다.

## 자세히
(LangGraph Graph API 문서 직접 확인 2026-12, langgraph 1.2.25로 아래 동작을 직접 실행해 확인.)
- **발생 조건(문서)**: 한 번의 실행이 재귀 한도를 넘는 슈퍼스텝을 실행하면 `GraphRecursionError`. 기본 한도는 1.1.4 이상 10,007(1.0.6~1.1.3은 10,000). 호출 설정 최상위에 `recursion_limit`을 주거나 환경 변수 `LANGGRAPH_DEFAULT_RECURSION_LIMIT`로 바꾼다. 개념은 [슈퍼스텝](#super-step).
- **직접 확인한 메시지**: `recursion_limit=5`로 자기 순환 그래프를 실행하자 `Recursion limit of 5 reached without hitting a stop condition. You can increase the limit by setting the recursion_limit config key.`가 났다. 이 예외 클래스의 상위 클래스는 파이썬 내장 `RecursionError`였다(상속 구조는 라이브러리 버전에 따라 바뀔 수 있다).
- **체크포인터가 있으면 상태가 남는다(직접 확인)**: `MemorySaver`를 붙이고 같은 `thread_id`로 실행했더니 오류가 났어도 `get_state()`가 `{'n': 5}`와 다음 노드 `('inc',)`를 돌려주었다. 한도를 200으로 올려 `invoke(None, config)`로 이어 실행하자 `{'n': 100}`까지 완료되었다. 즉 한도 도달이 곧 작업 손실은 아니다. 체크포인터가 없으면 이 방법을 쓸 수 없다.
- **처리 패턴**:
  1. `try/except GraphRecursionError`로 잡는다.
  2. 부분 결과를 상태에서 읽어 사용자에게 "여기까지 했고, 계속할까요?"를 묻거나 사람에게 넘긴다([상한 도달 시 부분 결과 저장](#partial-result-on-limit)).
  3. 단순히 한도를 키우기 전에 **왜 맴돌았는지** 로그·스트림으로 확인한다. 종료 조건이 틀렸거나 도구가 계속 실패하는 경우가 많다.
- **한도 정하기**: 정상 실행이 쓰는 슈퍼스텝 수의 상위 백분위에 여유를 두는 방식이 실용적이다([로그로 상한 정하기](#limit-from-percentile)). 한도를 너무 크게 두면 오류 전에 비용이 이미 많이 든다.
- **의도(이 지도의 해석)**: 이 오류는 버그 신호일 때가 많다. 프롬프트·종료 조건·도구 오류 처리를 점검한다.

## 그림으로 보기
```mermaid
flowchart LR
  R["그래프 실행"] --> C{"슈퍼스텝 ≤ recursion_limit"}
  C -->|예| R
  C -->|"아니오"| E["GraphRecursionError"]
  E --> S["체크포인트 상태 보존"]
  S --> H["사람 확인 후 한도 올려 재개"]
```
```mermaid
flowchart TD
  E["오류 발생"] --> Q{"체크포인터 있음?"}
  Q -->|예| G["get_state로 부분 결과 확인, 재개 가능"]
  Q -->|"아니오"| L["진행 상태 손실"]
```

## 예시
리서치 에이전트가 같은 검색 도구를 반복 호출하다 한도에 닿았다. 예외를 잡아 마지막 상태의 수집 자료를 요약해 사용자에게 보여 주고 "검색어 변경 후 계속할까요?"를 물었다. 원인은 도구가 빈 결과를 돌려줄 때 종료 조건이 없던 점이라 이를 고쳤다(가상 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GraphRecursionError | LangGraph 실행의 슈퍼스텝 한도 초과 |
| 파이썬 RecursionError | 함수 호출 깊이 초과(상위 클래스) |
| 타임아웃 | 시간 기준 중단 |
| [최대 반복 수](#max-iterations) | 에이전트 루프 횟수 상한이라는 설계 |

## 더 읽을거리
- [Graph API 개요 (LangGraph 문서)](https://docs.langchain.com/oss/python/langgraph/graph-api) — 재귀 한도와 오류, 기본값(직접 확인, 1차 출처).
