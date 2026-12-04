# /rename과 /resume

> `/clear`로 대화를 비우기 전에 `/rename`으로 세션에 이름을 붙여 두면, 나중에 `/resume`으로 그 세션을 찾아 이어서 작업할 수 있다. 맥락을 비우면서도 이전 작업으로 돌아갈 길을 남기는 습관.

## 쉽게 말하면
책상을 정리하려고 서류를 서랍에 치울 때 서랍에 라벨을 붙여 두는 것이다. 라벨이 있어야 나중에 "그 프로젝트 서류"를 바로 꺼낸다. 라벨 없이 치우면 비워진 책상은 깨끗해도 일을 이어 가기 어렵다.

## 자세히
(출처: Claude Code 비용 관리 문서를 열어 확인, 2026-12-04. 명령 동작의 세부는 버전에 따라 다를 수 있다.)
- **문서의 권고**: 관련 없는 작업으로 바꿀 때 `/clear`로 새로 시작한다. 오래된 맥락은 이후 모든 메시지에서 토큰을 낭비한다. `/clear` 전에 `/rename`으로 이름을 붙이고 나중에 `/resume`으로 돌아가라고 한다.
- **`/clear`의 효과**: 새 세션을 시작한다. `/usage`의 세션 합계는 `/clear` 때 초기화된다(v2.1.211 이전에는 프로세스 수명 동안 누적).
- **SDK 쪽 개념**: 세션 ID로 재개(resume)하면 읽은 파일, 분석, 수행한 행동 등 이전 맥락이 복원된다. 이어받은 호출의 결과는 세션 전체 지출을 포함한다([모델별 사용량 집계](#model-usage-accounting)).
- **언제 쓰나(제안)**: 하나의 큰 기능을 하던 세션을 두고 급한 버그를 처리해야 할 때, 이름을 `feature-login`처럼 목적이 드러나게 붙인다. 재개는 맥락을 되살리는 대신 그 맥락의 토큰 비용도 다시 진다는 점을 감안한다.
- **함정**: 이름이 모호하면(`test1`) 나중에 찾기 어렵다. 재개한 세션은 오래됐다면 캐시가 식었을 수 있다([캐시 수명 초과 미스](#cache-lifetime-miss)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant S as 세션 A
  participant N as 새 세션 B
  U->>S: /rename feature-login
  U->>N: /clear 후 버그 수정
  U->>S: /resume feature-login
  S-->>U: 이전 맥락 복원
```
```mermaid
flowchart LR
  A["목표 바뀜"] --> B["rename → clear"]
  B --> C["새 맥락으로 작업"]
  C --> D["필요하면 resume"]
```

## 예시
```text
/rename feature-login-oauth
/clear
(급한 버그 수정)
/resume feature-login-oauth
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| /clear | 맥락을 비우고 새 세션 시작 |
| /rename + /resume | 이름 붙여 두었다가 되돌아오기 |
| [한 세션 한 목표](#one-session-one-goal) | 이 습관의 원칙 |
| [캐시 수명 초과 미스](#cache-lifetime-miss) | 재개 시 비용 변수 |

## 더 읽을거리
- [Manage costs effectively (Claude Code)](https://code.claude.com/docs/en/costs) — Clear between tasks, rename, resume(열어서 확인).
