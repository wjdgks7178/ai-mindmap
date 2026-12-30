# workflow_dispatch

> GitHub Actions 워크플로를 **사람이 버튼이나 명령으로 직접 시작**하게 하는 트리거 이벤트. 예약(`schedule`)이 놓쳤거나 한 번만 돌리고 싶을 때, 입력값을 받아 실행할 때 쓴다.

## 쉽게 말하면
정해진 시각에 울리는 알람(`schedule`)과 별도로, 필요할 때 누르는 "지금 실행" 벨이 `workflow_dispatch`다. 벨을 누를 때 "어느 환경에서?" 같은 질문에 답하는 칸도 붙일 수 있다.

## 자세히
(GitHub Docs `workflow_dispatch` 절을 직접 읽었다.)
- **켜는 법**: 워크플로의 `on:`에 `workflow_dispatch:`를 추가한다.
- **기본 브랜치 조건**: 워크플로 파일이 **기본 브랜치에 있어야** 트리거되고 UI에 "Run workflow" 버튼이 나타난다.
- **실행 방법**: Actions 탭의 "Run workflow" 드롭다운, 또는 워크플로가 한 번이라도 실행된 뒤에는 GitHub CLI·API로 **임의 브랜치나 태그**를 대상으로 실행할 수 있다. 예: `gh workflow run run-tests.yml -f logLevel=warning -f environment=staging`.
- **입력(inputs)**: 파일에 이름·기본값·필수 여부를 정의한다. 예제에는 `choice`, `boolean`, `environment` 유형이 쓰인다. 브라우저에서는 필수 입력을 채워야 시작된다. 안에서는 `inputs` 컨텍스트로 읽는다.
- **`github.event.inputs` vs `inputs`**: 전자는 모든 값이 **문자열**, 후자는 `boolean`을 불리언으로 유지하고 나머지(`number` 포함)는 문자열이다. `choice`는 하나의 문자열로 풀린다.
- **한계(문서)**: 최상위 입력 속성은 **최대 25개**, 입력 페이로드는 **최대 65,535자**.
- **컨텍스트**: `GITHUB_REF`는 실행 대상 브랜치·태그, `GITHUB_SHA`는 그 ref의 마지막 커밋.
- **스케줄과 함께 쓰기(해석)**: `on:`에 `schedule`과 `workflow_dispatch`를 같이 두면 누락·비활성화에 대비한 수동 보조 경로가 된다([60일 비활성화](#schedule-60-day-inactivity), [정각 지연 회피](#schedule-delay-avoid-hour)).

## 그림으로 보기
```mermaid
flowchart LR
  A["Run workflow 버튼"] --> W["워크플로 실행"]
  B["gh workflow run"] --> W
  C["REST API 호출"] --> W
  S["schedule"] --> W
```
```mermaid
flowchart TD
  I["입력 정의<br/>choice·boolean·environment"] --> V["실행 시 값 입력"]
  V --> X["inputs 컨텍스트로 사용"]
```

## 예시
```yaml
on:
  schedule:
    - cron: "17 3 * * *"
  workflow_dispatch:
    inputs:
      dry_run:
        type: boolean
        default: true
```
- 데이터 수집 워크플로가 주말에 멈췄을 때 사람이 `gh workflow run collect.yml`로 바로 따라잡는다.
- 교육 활용: 같은 워크플로를 자동(예약)과 수동(dispatch)으로 실행하는 두 경로 그림을 그려 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `workflow_dispatch` | 사람·스크립트가 수동 트리거 |
| `schedule` | 정해진 시각 자동 트리거 |
| `repository_dispatch` | 외부 시스템이 API로 보내는 사용자 정의 이벤트 |
| [cron 다섯 필드](#cron-syntax-five-fields) | schedule의 시각 표기 |

## 더 읽을거리
- [Events that trigger workflows — workflow_dispatch (GitHub Docs)](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch) — 입력, 제한, 실행 방법(직접 읽음).
