# maxTurns·effort로 비용 제한

> Claude Code 서브에이전트 정의 파일의 **`maxTurns`(에이전트 턴 수 상한)와 `effort`(노력 수준)**로 서브에이전트가 쓰는 시간과 토큰을 제한하는 방법. `model` 선택(예: haiku)과 함께 쓰면 비용 설계의 세 손잡이가 된다.

## 쉽게 말하면
외주 직원에게 "최대 20번까지만 시도하고, 중간 정도 공을 들여서, 가벼운 도구로 해 주세요"라고 일을 맡기는 것과 같다. 시간 상한(턴 수), 공들이는 정도(노력), 인건비(모델)를 각각 정해 두면 예상치 못한 청구서를 막을 수 있다.

## 자세히
(Claude Code 문서 "Custom subagents"의 프런트매터 표를 2026-12-18에 직접 읽음)
- **`maxTurns`**: 서브에이전트가 멈추기 전의 **최대 에이전트 턴 수**. 예제는 `maxTurns: 20`. 무한 루프·과도한 탐색에 대한 안전장치.
- **`effort`**: `low`·`medium`·`high`·`xhigh`·`max` 중 선택. 모델이 얼마나 깊이 생각하고 일할지의 수준이며 높을수록 토큰과 시간이 늘어난다(일반적 해석).
- **`model`**: `sonnet`·`opus`·`haiku`·`fable`, 전체 모델 ID, 또는 `inherit`(메인 따라감). 가벼운 탐색·검색 서브에이전트에 작은 모델을 쓰는 것이 흔한 비용 절감책 → [리드 큰 모델·서브 작은 모델](#subagent-model-mix).
- **함께 쓰는 제한**: `tools`/`disallowedTools`로 도구를 줄이고, `permissionMode`로 권한 범위를 정하고, `isolation: worktree`로 임시 git 작업트리에서 실행해 파일 충돌을 막는다.
- **설계 요령(해석)**: ① 탐색 전용은 `maxTurns` 짧게 + 낮은 effort + 작은 모델 ② 어려운 설계 검토만 높은 effort ③ 제한에 걸려 중간에 멈추면 **요약에 미완료 사실을 적게** 지시 ④ 정기 실행(자동화)에서는 상한이 필수.
- **한계**: `maxTurns`는 턴 수 제한이지 토큰 상한이 아니다. 한 턴에 큰 파일을 읽으면 토큰이 많이 든다.

## 그림으로 보기
```mermaid
flowchart TD
    S["서브에이전트 실행"] --> T{"턴 수 < maxTurns?"}
    T -->|"예"| W["도구 호출·사고<br/>effort 수준대로"]
    W --> T
    T -->|"아니오"| E["중단 후 요약 반환"]
```
```mermaid
flowchart LR
    C["비용 손잡이"] --> A["model: haiku~opus"]
    C --> B["effort: low~max"]
    C --> D["maxTurns: 턴 상한"]
    C --> F["tools: 도구 제한"]
```

## 예시
```markdown
---
name: log-scanner
description: 로그에서 오류 패턴을 찾는다. 배포 직후 사용.
tools: Read, Grep, Glob
model: haiku
effort: low
maxTurns: 10
---
```
- 야간 자동 점검 서브에이전트에 `maxTurns: 10`을 둬 폭주 시에도 비용이 일정 범위로 묶인다.
- 교육 포인트: "AI 에이전트에게 예산과 마감을 준다"는 관리 개념을 설명하기 좋다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| maxTurns | 일하는 **횟수** 상한 |
| effort | 한 번 일할 때의 **깊이** 수준 |
| [max_tokens](#max-tokens) | 한 응답의 출력 길이 상한(API 파라미터) |
| [루프 예산](#loop-budget) | 시간·토큰으로 반복을 제한하는 일반 개념 |

## 더 읽을거리
- [Custom subagents (Claude Code 문서)](https://code.claude.com/docs/en/sub-agents) — `maxTurns`·`effort`·`model`·`isolation` 프런트매터 필드를 확인.
