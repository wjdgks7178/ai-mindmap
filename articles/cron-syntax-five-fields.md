# cron 다섯 필드

> 정해진 시각에 작업을 반복 실행할 때 쓰는 표기. 공백으로 구분한 **분·시·일·월·요일** 다섯 칸으로 "언제"를 적는다. GitHub Actions의 `schedule`도 이 POSIX cron 문법을 쓴다.

## 쉽게 말하면
알람 앱에서 "평일 오전 9시마다"를 정하듯, cron은 다섯 칸짜리 양식에 시간을 채운다. 칸이 `*`이면 "아무 때나", 숫자면 "그때만"이다.

## 자세히
(GitHub Docs `schedule` 이벤트 절을 직접 읽었다.)
- **다섯 필드(순서대로)**
  | 칸 | 범위 |
  |---|---|
  | 분 | 0–59 |
  | 시 | 0–23 |
  | 일 | 1–31 |
  | 월 | 1–12 또는 JAN–DEC |
  | 요일 | 0–6 또는 SUN–SAT |
- **연산자 네 가지**(어느 칸에서든): `*` 모든 값, `,` 목록, `-` 범위, `/` 간격. 예: `20/15 * * * *`은 매시 20분, 35분, 50분에 실행.
- **예**: `30 5 * * 1-5` 월~금 5시 30분, `0 */6 * * *` 6시간마다 정각(`*/6`은 0부터 6 간격), `15 4,16 * * *` 4시 15분과 16시 15분.
- **지원하지 않음**: `@daily`, `@weekly` 같은 단축어.
- **GitHub 한정 사항**: 최소 간격 5분, 기본 UTC([시간대 UTC와 timezone](#schedule-utc-timezone)), 기본 브랜치의 워크플로만 실행([정각 지연 회피](#schedule-delay-avoid-hour), [60일 비활성화](#schedule-60-day-inactivity)).
- **함정(해석)**: 일과 요일을 둘 다 지정하면 환경마다 "또는/그리고" 해석이 달라 헷갈린다. 한쪽을 `*`로 두는 편이 안전하다. 이 문서의 읽은 범위에는 해당 규칙이 없다.

## 그림으로 보기
```mermaid
flowchart LR
  A["분 0-59"] --> B["시 0-23"] --> C["일 1-31"] --> D["월 1-12"] --> E["요일 0-6"]
```
```mermaid
flowchart TD
  X["30 5 * * 1-5"] --> Y["분=30"]
  X --> Z["시=5"]
  X --> W["일·월=아무 때나"]
  X --> V["요일=월~금"]
```

## 예시
```yaml
on:
  schedule:
    - cron: "17 3 * * 1-5"   # UTC 기준 평일 03:17
```
- 교육 활용: 자연어 일정("매주 금요일 오후 6시")을 cron으로 바꾸고 UTC로 보정하는 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| cron 식 | 반복 시각을 적는 다섯 칸 표기 |
| `@daily` | 단축어. GitHub에서는 미지원 |
| [`workflow_dispatch`](#actions-schedule-cron) | 사람이 직접 실행하는 트리거 |
| 시간대 | 기본 UTC. 다르게 쓰려면 timezone |

## 더 읽을거리
- [Events that trigger workflows — schedule (GitHub Docs)](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) — 다섯 필드, 연산자, 제한(직접 읽음).
