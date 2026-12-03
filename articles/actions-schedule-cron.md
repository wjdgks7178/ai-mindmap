# 예약 실행 (cron)

> GitHub Actions의 `schedule` 이벤트로 **정해진 시각에 워크플로를 자동 실행**하는 방법이다. 매일 아침 리포트 생성, 주간 의존성 점검, 야간 데이터 갱신 같은 반복 작업을 서버 없이 돌린다.

## 쉽게 말하면
**알람 시계**를 맞춰 두는 것이다. "매주 월요일 9시에 이 작업을 시작해"라고 적어 두면 사람이 없어도 시간이 되면 실행된다. 단, 알람이 UTC 기준이거나 정각에 몰려 몇 분 늦게 울릴 수 있다.

## 자세히
(출처: GitHub 문서 "Events that trigger workflows"의 schedule 절을 열어 확인, 2026-12-03. 조건은 바뀔 수 있다.)
- **문법**: POSIX cron 다섯 필드 — **분, 시, 일, 월, 요일**. 연산자 `*`, `,`, `-`, `/`. `@daily` 같은 단축 표기는 **지원하지 않는다.**
- **시간대**: 기본 **UTC**. 선택적으로 IANA 시간대(예 `America/New_York`)를 지정할 수 있다.
- **최소 간격**: **5분마다**.
- **실행 대상**: **기본 브랜치의 최신 커밋**만. 다른 브랜치에 있는 워크플로는 예약으로 돌지 않는다.
- **지연**: 부하가 높을 때, 특히 **매 시 정각 무렵** 지연될 수 있다. 다른 분(minute)으로 잡으면 위험이 줄어든다.
- **비활성화**: **공개 저장소**는 **60일간 저장소 활동이 없으면** 예약 워크플로가 비활성화된다(수동 재활성화 가능).
- **actor**: 기본 브랜치를 바꾸는 등 일부 변경이 워크플로의 `actor`를 바꾼다.
- **예(문서)**
```yaml
on:
  schedule:
    - cron: '0 9 * * 1'
      timezone: 'Europe/London'
```
  런던 시각 매주 월요일 09:00 실행.
- **운영 팁(일반론)**: 작업은 **멱등**하게(두 번 돌아도 안전), 정각을 피해 `17 3 * * *`처럼 분을 어긋나게, 실패 알림을 설정, 한국 시각(KST)은 UTC+9이므로 오전 9시는 UTC 0시. `workflow_dispatch`도 함께 두어 수동 재실행을 가능하게 한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["cron: 0 9 * * 1"] --> G["GitHub 스케줄러"]
  G --> R["기본 브랜치 최신 커밋의 워크플로 실행"]
  R --> J["잡: 리포트 생성·알림"]
```
```mermaid
flowchart TD
  F["cron 다섯 필드"] --> F1["분"]
  F --> F2["시"]
  F --> F3["일"]
  F --> F4["월"]
  F --> F5["요일"]
```

## 예시
```yaml
on:
  schedule:
    - cron: '17 0 * * *'     # 매일 UTC 00:17 = KST 09:17 (정각 회피)
  workflow_dispatch:          # 수동 실행도 허용
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - run: ./make_report.sh
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `schedule` | 시각 기반 자동 실행(기본 브랜치, UTC) |
| `workflow_dispatch` | 사람이 수동으로 실행 |
| `push`·`pull_request` | 코드 변경 이벤트로 실행 |
| 서버 cron | 서버를 직접 운영해야 함 |
| [GitHub Actions](#github-actions) | 상위 개념 |

## 더 읽을거리
- [GitHub — Events that trigger workflows (schedule)](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows) — cron 문법, UTC, 지연, 60일 비활성화(열어서 확인).
