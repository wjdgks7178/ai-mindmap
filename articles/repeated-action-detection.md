# 반복 행동 감지

> 최근 도구 호출 기록에서 **같은 도구를 같은 인자로 계속 부르거나, 같은 결과가 반복되는 패턴**을 찾아 무한 루프 신호로 잡는 장치다. 걸리면 방향 전환을 권하거나 실행을 끊는다.

## 쉽게 말하면
같은 문을 열었다 닫기를 반복하는 사람을 보면 경비원이 "다른 길로 가 보세요"라고 말하거나, 계속하면 아예 건물 밖으로 안내한다. 기록을 보고 "같은 동작의 반복"을 알아채는 일이다.

## 자세히
(출처: Pydantic AI Harness의 "Detect loops" 문서, 2026-12-04 열어 확인. 이 라이브러리는 한 구현 예일 뿐이며 다른 프레임워크는 값이 다를 수 있다.)
- **검사 창(문서)**: 기본 `window=10`, 즉 **최근 도구 호출 10개**를 본다(최소 2).
- **패턴과 기본 임계값(문서)**:
  - `repeated_call` 5: 같은 도구·같은 인자를 창 안에서 5번 호출(결과와 무관)
  - `repeated_result` 3: 같은 호출이 같은 결과를 3번 연속 반환
  - `alternating_calls` 3: A-B-A-B처럼 두 호출이 번갈아 3사이클
  - `repeated_text` 3: 도구 호출 없이 같은 텍스트 응답이 연속
  인자는 키를 정렬한 JSON으로 비교해 순서 차이를 무시한다. 임계값을 `None`으로 두면 그 검사를 끈다. 임계값이 창 안에 들어가야 하며, 안 맞으면 생성 시 `ValueError`.
- **감지 시 동작(문서)**: `action='nudge'`(기본)는 모델에게 "접근을 바꾸거나 무엇이 막는지 설명하라"는 시스템 메시지를 주고, `'error'`는 `LoopDetectedError`로 실행을 끝내며, 사용자 정의 핸들러도 가능하다.
- **다른 구현의 경향(검색 결과 요약, 확인 정도 낮음)**: 같은 호출 3회 연속을 경고 기준으로 삼거나 경고 뒤 하드 스톱으로 단계를 올리는 구현이 있다.
- **한계(해석)**: 정상적 반복(폴링, 재시도)과 구분해 임계값을 조정해야 하며, 너무 낮으면 오탐으로 멀쩡한 작업이 끊긴다. 한도 종료([종료 사유 기록](#terminal-reason-logging))와 병행한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출 기록 최근 10개"] --> D{"같은 도구·인자 5회?"}
  D -->|"예"| A["nudge: 접근을 바꿔라"]
  D -->|"아니오"| E{"A-B 번갈아 3사이클?"}
  E -->|"예"| A
  A -->|"계속 반복"| X["error: 실행 종료"]
```
```mermaid
flowchart LR
  P1["repeated_call"] --- P2["repeated_result"] --- P3["alternating_calls"] --- P4["repeated_text"]
```

## 예시
```python
agent = Agent('anthropic:claude-opus-5-5',
  capabilities=[DetectLoops(window=10, repeated_call_threshold=5, action='error')])
```
- 같은 `grep` 명령을 같은 결과로 5번 부르는 에이전트에게 "접근을 바꿔라" 메시지를 주입.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 반복 행동 감지 | 호출 패턴으로 루프 탐지 |
| 턴·예산 한도 | 횟수·비용 상한 |
| [포기하고 보고하기](#give-up-and-report) | 막혔을 때의 마무리 방식 |
| [에이전트 종료 조건](#loop-termination) | 상위 개념 |

## 더 읽을거리
- [Detect loops (Pydantic AI Harness)](https://pydantic.dev/docs/ai/harness/detect-loops/) — 창·임계값·동작(열어 확인).
