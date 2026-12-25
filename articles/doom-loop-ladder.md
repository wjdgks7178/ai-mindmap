# doom loop 대응 사다리

> 같은 행동이 반복될수록 대응을 한 칸씩 세게 하는 단계 구조: 기록(observe) → 일러주기(steer) → 더 강한 모델(escalate) → 호출 거부(block) → 실행 종료(stop).

## 쉽게 말하면
같은 곳에서 계속 틀리는 학생에게 처음엔 메모만 해 두고, 다음엔 "같은 걸 반복하고 있어"라고 말해 주고, 그래도 안 되면 선생님을 붙여 주고, 그래도 안 되면 그 문제를 못 풀게 막고, 끝내 안 되면 수업을 끝낸다. 바로 퇴장시키지 않고 단계별로 올린다.

## 자세히
(OpenRouter Agent SDK 문서 "Doom loop detection" 직접 확인 2026-12. 벤더 문서이며 Python SDK에는 내장 옵션이 아직 없다고 명시.)
- **5단계**:
  - **observe**: `DoomLoopDetected` 훅만 발생. 실행은 바꾸지 않음.
  - **steer**(기본 꺼짐): 다음 턴 전에 "같은 일을 반복 중"이라는 메시지를 모델에 보낸다.
  - **escalate**(기본 꺼짐, `escalation` 설정 필요): 다음 한 턴을 더 강한 모델 또는 강제 advisor 상담으로 실행한 뒤 원래 모델로 복귀.
  - **block**: 반복되는 호출을 실행 거부하고, 이유를 설명한 오류를 모델에 돌려 방향 전환을 유도.
  - **stop**: 실행을 `doom_loop` 사유로 종료. 미완료 도구 호출에는 오류 출력을 채워 저장된 대화가 유효하고 재개 가능.
- **권장 기본값**: `observe@2, block@3, stop@6`(`doomLoop: true`). 사용자 정의 예: `{observe: 2, escalate: 3, block: 5, stop: 8}`.
- **여러 임계값에 동시에 걸리면** 가장 센 동작이 이긴다. 약한 동작이 더 높은 임계값이면 영원히 발동하지 않는다(SDK가 경고).
- **한계(문서)**: 입력이 계속 바뀌는 루프(예: 새 타임스탬프)는 못 잡고(→ `loopKey`로 무시할 필드를 지정), 문구만 바꾼 텍스트 반복이나 앱 코드가 직접 실행한 호출도 못 잡는다.
- **이 지도의 정리**: 사다리의 핵심은 "싼 대응부터"다. 일러주기·모델 올리기는 일을 살리는 쪽, block·stop은 비용을 막는 쪽이다. 다른 프레임워크에서도 [반복 도구 호출 검출](#repeated-tool-call-detection) 위에 같은 구조를 직접 만들 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
  R["같은 호출 연속"] --> O["2회: observe 기록"]
  O --> E["3회: escalate 강한 모델"]
  E --> B["5회: block 호출 거부"]
  B --> S["8회: stop 종료"]
```

## 예시
```ts
doomLoop: { ladder: { observe: 2, escalate: 3, block: 5, stop: 8 },
            escalation: { model: "...", maxEscalations: 2 } }
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사다리 | 반복 횟수에 따라 대응을 단계별로 강화 |
| [반복 도구 호출 검출](#repeated-tool-call-detection) | 반복을 알아채는 감지 부분 |
| 최대 반복 수(max iterations) | 반복 종류와 무관한 총량 상한 |
| [전략 전환](#strategy-switch-on-plateau) | 사다리의 steer·escalate에 해당하는 접근 변경 |

## 더 읽을거리
- [OpenRouter: Doom loop detection](https://openrouter.ai/docs/agent-sdk/call-model/doom-loop-detection) — 5단계·임계값·한계(직접 읽음).
