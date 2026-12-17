# 비동기 도구 실행

> 모델이 한 번에 여러 도구를 요청했을 때 **`asyncio.gather` 같은 비동기 방식으로 동시에 실행**해 전체 대기 시간을 줄이는 패턴.

## 쉽게 말하면
세탁기·식기세척기·오븐을 차례로 기다리지 않고 한꺼번에 돌린 뒤 모두 끝나면 확인하는 것이다. 서로 영향이 없을 때만 가능하다.

## 자세히
(Anthropic 문서 *Parallel tool use*, 직접 읽음)
- **API는 순서를 강제하지 않는다**: 한 응답에 `tool_use` 블록이 여러 개 있어도 동시(`Promise.all`, `asyncio.gather`)·순차·혼합 실행 모두 가능.
- **언제 병렬?**: 독립적인 읽기 전용 작업(파일 3개 읽기, 검색 여러 개). **부수 효과·공유 상태·순서 의존**이 있으면 순차.
- **프롬프트로 병렬 유도**: 문서가 제시하는 시스템 프롬프트 예: "효율을 위해 독립적인 작업이 여러 개면 관련 도구를 순차가 아니라 동시에 호출하라." 파일 3개를 읽을 땐 도구 호출 3개를 병렬로 하라는 식으로 구체화할 수도 있다.
- **파이썬 패턴(일반적 구현, 해석)**
  ```python
  import asyncio
  async def run_all(tool_uses):
      results = await asyncio.gather(*(run_tool(tu) for tu in tool_uses), return_exceptions=True)
      return [
        {"type":"tool_result","tool_use_id":tu.id,
         "content": str(r), **({"is_error":True} if isinstance(r, Exception) else {})}
        for tu, r in zip(tool_uses, results)
      ]
  ```
  `return_exceptions=True`로 하나가 실패해도 나머지 결과를 잃지 않고, 각 결과를 `tool_use_id`에 맞춰 한 메시지로 돌려준다 → [tool_result 짝 맞추기](#tool-result-matching), [도구 호출 오류 처리](#tool-call-error-handling).
- **SDK 대안**: SDK의 Tool Runner가 여러 도구 호출의 처리와 결과 포맷을 대신한다(문서). 직접 제어가 필요할 때만 수동 구현.
- **주의**: 동시 호출 수 제한(속도 제한·DB 연결 수), 타임아웃, 취소 처리.
- **효과의 크기는 모델·작업별로 다르다.** Anthropic 연구 시스템은 서브에이전트와 도구를 병렬화해 복잡한 조사 시간을 최대 90% 줄였다고 보고하지만 이는 해당 시스템의 사례다.

## 그림으로 보기
```mermaid
flowchart LR
    M["모델: 도구 3개 요청"] --> G["asyncio.gather"]
    G --> A["도구 A"]
    G --> B["도구 B"]
    G --> C["도구 C"]
    A --> R["결과 한 메시지로"]
    B --> R
    C --> R
```
```mermaid
flowchart TD
    Q{"독립적인 읽기 전용?"} -->|"예"| P["병렬"]
    Q -->|"아니오: 쓰기·순서 의존"| S["순차"]
```

## 예시
- 사용자 질문 "서울·부산·제주 날씨와 시간"에 `get_weather`·`get_time` 6건 → 동시에 실행해 가장 느린 호출 시간만 기다린다.
- 교육 포인트: 순차 3초×3 = 9초 vs 병렬 약 3초의 체감 차이.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 비동기 도구 실행 | 앱이 여러 호출을 동시에 처리 |
| [병렬 도구 사용](#parallel-tool-use) | 모델이 한 번에 여러 호출을 요청 |
| [서브에이전트](#subagents) | 에이전트 단위의 병렬 작업 |
| [병렬 작업 표시](#parallel-task-marking) | 작업 계획에서 병렬 가능 표시 |

## 더 읽을거리
- [Parallel tool use (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) — 실행 의미론과 프롬프트 예(직접 읽음).
