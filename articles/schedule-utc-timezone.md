# 예약 시간대 UTC와 timezone

> GitHub Actions의 예약 실행은 **기본이 UTC**다. 한국 시간(UTC+9) 오후 12시에 돌리려면 `cron`을 UTC로 환산해 `0 3 * * *`처럼 쓰거나, `timezone` 키에 IANA 시간대 이름(`Asia/Seoul`)을 적는다.

## 쉽게 말하면
전 세계 사람이 모이는 화상 회의에서 "오후 3시"라고만 하면 어느 나라 3시인지 모른다. UTC는 모두가 공통으로 쓰는 기준 시계다. 기준을 안 적으면 UTC로 읽는다.

## 자세히
(GitHub Docs `schedule` 이벤트 절을 직접 읽었다. `timezone` 키 문법의 정확한 자리는 문서의 예를 따르되 이 글에서는 일반 형태만 설명한다.)
- **기본**: 스케줄은 UTC로 실행. `timezone` 키에 IANA 시간대 문자열(예: `America/New_York`)을 더하면 그 지역 시계로 해석한다.
- **환산 예(UTC+9, 서머타임 없음)**: KST 12:00 = UTC 03:00 → `0 3 * * *`. KST 01:00은 전날 UTC 16:00이므로 `0 16 * * *`이고 요일 지정이 있으면 하루 밀린다. 한국은 서머타임이 없어 환산이 일정하다.
- **서머타임 주의(문서)**: 봄에 시계가 앞으로 가며 **건너뛴 시각**에 걸린 스케줄은 **다음 유효 시각**으로 옮겨진다. 시간대를 쓰면 이런 전환일에 의도와 다르게 움직일 수 있다.
- **고르는 기준(해석)**: 서머타임이 있는 지역은 `timezone`을 쓰는 편이 사람의 일정과 맞고, 한국처럼 서머타임이 없으면 UTC로 환산한 cron도 안정적이다. 어느 쪽이든 워크플로 주석에 "KST 기준"을 적어 둔다.
- **함정**: 알림은 cron을 마지막으로 수정한 사용자에게 간다. 시간대를 안 적었는데 로컬 시간 기준으로 오해해 9시간 어긋나게 쓰는 실수가 흔하다.

## 그림으로 보기
```mermaid
flowchart LR
  K["KST 12:00"] -- "UTC+9 빼기" --> U["UTC 03:00"]
  U --> C["cron: 0 3 * * *"]
```
```mermaid
flowchart TD
  T{"timezone 키가 있는가"} -- 없음 --> U["UTC로 해석"]
  T -- 있음 --> I["IANA 시간대로 해석<br/>서머타임 전환 규칙 적용"]
```

## 예시
```yaml
on:
  schedule:
    - cron: "0 3 * * *"   # 매일 KST 12:00 (UTC 03:00)
```
- 교육 활용: 서울·뉴욕·런던의 같은 순간을 표로 쓰고 UTC로 통일하는 시간대 변환 퀴즈.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| UTC | 서머타임 없는 세계 기준 시간 |
| KST | UTC+9, 서머타임 없음 |
| IANA 시간대 | `Asia/Seoul` 같은 지역 이름. 전환 규칙 포함 |
| [cron 다섯 필드](#cron-syntax-five-fields) | 시각 자체를 적는 표기 |

## 더 읽을거리
- [Events that trigger workflows — schedule (GitHub Docs)](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) — UTC 기본, timezone 키, 서머타임 처리(직접 읽음).
