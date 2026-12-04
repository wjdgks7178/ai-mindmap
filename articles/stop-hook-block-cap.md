# Stop 훅 차단 상한

> Stop 훅이 **연속 8번 Claude를 되돌려 보내면, 9번째 차단은 Claude Code가 무시하고 턴을 끝내는** 안전장치다. 영원히 풀리지 않는 조건 때문에 무한 루프에 빠지는 것을 막는다.

## 쉽게 말하면
출입구 검사원이 "서류 다시 써 오세요"를 계속 외치는 상황이다. 서류가 영영 통과할 수 없는 양식이면 직원은 평생 자리와 출입구를 오간다. 그래서 건물 규칙으로 "연속 8번까지만 돌려보내고, 그다음엔 일단 내보낸다"를 정해 둔 것이다. 중간에 직원이 실제로 일(도구 호출)을 하면 횟수는 0부터 다시 센다.

## 자세히
(출처: Claude Code 공식 Hooks 문서의 Stop 절, 2026-12-04 열어 확인.)
- **상한 규칙(문서)**: "8-consecutive-continuation cap" — Stop 훅이 턴을 **연속 8번** 이어 가게 한 뒤에는, 다음 차단을 Claude Code가 **덮어쓰고 턴을 끝낸다**. 연속 횟수는 **Claude가 도구를 한 번 호출할 때마다 초기화**된다.
- **조정**: 환경 변수 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`으로 상한을 올릴 수 있다.
- **`stop_hook_active` 입력 필드**: Stop 훅 입력에는 이 값이 있고, **이미 훅 때문에 계속 일하는 중이면 `true`**다. 문서는 "영원히 해소되지 않을 조건에 계속 막는 일"을 피하려고 이 값이나 대화 기록을 확인하라고 한다.
- **차단 방법 두 가지**: 종료 코드 2(+stderr 이유) 또는 JSON `{"decision":"block","reason":"..."}`. 문서에 따르면 `continue: false`는 종료 코드 2보다 우선해 턴을 끝낸다.
- **의미**: 상한은 "검사가 통과했다"는 뜻이 아니다. **검사가 실패한 채로 끝날 수 있다.** 그래서 마지막 응답에 미해결 사실이 드러나는지 사람이 확인해야 한다(해석).
- **설계 팁(일반론)**: 훅 안에서 `stop_hook_active`가 true인데 같은 오류가 반복되면 훅이 스스로 통과시키거나 "해결 불가" 메시지를 남기는 편이 낫다.

## 그림으로 보기
```mermaid
flowchart TD
  A["Claude가 끝내려 함"] --> B{"Stop 훅 실패?"}
  B -->|"아니오"| E["턴 종료"]
  B -->|"예"| C{"연속 차단 8회 넘음?"}
  C -->|"예"| E
  C -->|"아니오"| D["이유 전달 후 계속 작업"]
  D -->|"도구 호출하면 횟수 초기화"| A
```
```mermaid
sequenceDiagram
  participant C as Claude
  participant H as Stop 훅
  loop 연속 8번
    C->>H: 끝내려 함
    H-->>C: 차단 + 이유
  end
  C->>H: 9번째 시도
  H-->>C: 차단하려 하지만
  Note over C: Claude Code가 차단을 무시하고 종료
```

## 예시
- 환경 문제로 `pnpm tsc`가 항상 실패하는 저장소: 상한이 없으면 Claude가 헛수고를 계속하지만, 상한 덕에 8번 뒤 멈춘다.
- 긴 테스트 수리 작업에서 상한이 모자라면 `export CLAUDE_CODE_STOP_HOOK_BLOCK_CAP=20`처럼 값을 올린다(올릴수록 비용·시간 증가).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Stop 훅 차단 상한 | 연속 차단 횟수 제한(도구 호출 시 초기화) |
| [Stop 훅 완료 게이트](#stop-hook-gate) | 종료 시점 검사 자체 |
| `stop_hook_active` | 훅 때문에 계속 중인지 알려 주는 입력 값 |
| [검사 강도 사다리](#check-strictness-ladder) | 부탁에서 독립 리뷰까지 강제 단계 |

## 더 읽을거리
- [Hooks reference — Stop](https://code.claude.com/docs/en/hooks) — 8회 상한·`stop_hook_active` 원문(열어 확인).
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — Stop 훅 예시.
