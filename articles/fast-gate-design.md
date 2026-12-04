# 빠른 게이트 설계

> 종료 게이트(Stop 훅)는 **몇 초~수십 초에 끝나는 빠른 검사만** 두고, 느린 검사는 훅 밖(CI·`/goal`·별도 실행)으로 보내는 설계 원칙이다.

## 쉽게 말하면
출입구 검사대에서 건강검진 전체를 하면 줄이 끝없이 길어진다. 체온 재기처럼 5초면 끝나는 확인만 문에 두고, 정밀검사는 따로 예약하는 것과 같다.

## 자세히
(출처: Claude Code Hooks 문서의 timeout·async 절과 Best practices의 Stop 훅 절, 2026-12-04 열어 확인. "빠르게 두라"는 문장 자체는 문서에 없고 아래 사실에서 끌어낸 **해석**이다.)
- **Stop 훅은 매 종료 시도마다 돈다.** 연속 8번 차단되면 상한이 적용되므로([차단 상한](#stop-hook-block-cap)) 한 번의 수리 사이클마다 검사 시간이 곱해진다(해석).
- **타임아웃 기본값(문서)**: `command` 600초, `prompt` 30초, `agent` 60초. 기본값이 10분이라 느린 검사를 넣어도 막히지 않지만 그만큼 대기가 길다. `"timeout": 30`처럼 줄여 두는 것이 안전하다.
- **타임아웃되면(문서)**: command 훅은 취소되고 출력이 버려져 **대부분의 이벤트에서 결정이 없는 것**이 된다. 또 `onFailure: "block"`은 Stop에는 효과가 없다. 느리게 만들면 게이트가 조용히 풀릴 수 있다는 뜻이다.
- **느린 검사의 대안(문서)**: `async: true`는 Claude를 막지 않고 백그라운드로 실행하며 타임아웃이 적용되지 않는다. `asyncRewake: true`는 백그라운드로 돌다 종료 코드 2면 Claude를 깨워 stderr를 시스템 알림으로 전달한다.
- **설계 규칙(해석)**: ① 증분 검사(변경 파일만 `tsc`·`eslint`) ② 단위 테스트 일부만 ③ 전체 통합 테스트는 CI ④ 출력은 앞 20줄만 stderr로.

## 그림으로 보기
```mermaid
flowchart LR
  A["Stop 훅 게이트"] --> B["빠른 검사<br/>타입체크·린트"]
  C["훅 밖"] --> D["전체 테스트·E2E"]
  D --> E["CI·/goal·asyncRewake"]
```
```mermaid
flowchart TD
  Q{"검사에 걸리는 시간"}
  Q -->|"수 초"| G["Stop 훅 게이트"]
  Q -->|"수 분"| R["async 또는 asyncRewake"]
  Q -->|"수십 분"| CI["CI에서"]
```

## 예시
- 게이트: `pnpm tsc --noEmit 1>&2 || exit 2` (증분 모드면 대개 몇 초).
- 느린 검사: 전체 e2e는 `async: true` 훅이나 CI로 보내고 실패 시 `asyncRewake`로 알린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 빠른 게이트 | 종료 시점 동기 검사, 수 초 단위 |
| `async` 훅 | Claude를 막지 않음, 타임아웃 미적용 |
| `asyncRewake` | 백그라운드 실행 후 exit 2면 Claude를 깨움 |
| [Stop 훅 완료 게이트](#stop-hook-gate) | 게이트 자체 |

## 더 읽을거리
- [Hooks reference](https://code.claude.com/docs/en/hooks) — timeout 기본값·async 옵션(열어 확인).
- [Best practices](https://code.claude.com/docs/en/best-practices) — Stop 훅 예시(열어 확인).
