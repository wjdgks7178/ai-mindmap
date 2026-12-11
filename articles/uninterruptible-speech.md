# 끼어들기 불가 발화

> 끼어들기 불가 발화(uninterruptible speech)는 음성 AI의 **특정 발화를 사용자가 말을 시작해도 끊기지 않고 끝까지 말하도록 지정**하는 설정이다. 약관 고지, 결제 확인 문구처럼 빠뜨리면 안 되는 안내에 쓴다.

## 쉽게 말하면
공항 안내방송이 승객이 말한다고 중간에 멈추면 안 되는 것처럼, 법적 고지는 끝까지 나가야 한다. 일반 대화는 사람 말에 양보하되, "이 구간은 방송 중"이라는 표시를 붙인 발화만 끝까지 이어 가는 것이다.

## 자세히
(LiveKit Agents 문서 "Disabling interruptions" 직접 읽음, 2026-12-11. 이름·동작은 LiveKit 기준.)
- **4개 층에서 끌 수 있다**
  1. **발화 단위**: `session.say("...", allow_interruptions=False)` 또는 `session.generate_reply(instructions="약관을 읽어라", allow_interruptions=False)`.
  2. **도구 실행 단위**: 함수 도구 안에서 `run_ctx.disallow_interruptions()`(Node.js는 `ctx.disallowInterruptions()`) — 그 도구 호출 중에 시작된 발화가 끼어들기 불가가 된다.
  3. **세션·에이전트 전체**: `turn_handling={"interruption": {"enabled": False}}`.
  4. **실시간(realtime) 모델 사용 시**: 모델 쪽 서버 감지와 얽힌다(아래).
- **`discard_audio_if_uninterruptible`**: True이면 AI가 끼어들기 불가 상태로 말하는 동안 **버퍼에 쌓인 사용자 오디오를 버린다**(실시간 모델에서는 그 오디오를 모델로 전달할지 결정). 끼어들기가 켜져 있어도 적용된다. 즉 사용자가 말한 내용이 끝난 뒤 처리되지 않게 할 수 있다.
- **`interrupt()`와 `force`**: 끼어들기 불가 발화에 `interrupt()`를 부르면 오류가 나고, `force=True`(Node.js 핸들은 위치 인자 `true`)로만 강제 종료할 수 있다. 세션의 `interrupt()`는 **재생 순서대로 대기열을 끊다가 첫 불가 항목에서 멈춘다**(그 항목과 뒤는 그대로 재생, 경고 로그에 막은 발화 ID). `session.interrupt(force=True)`는 전체 대기열을 끊는다. 이미 끝났거나 끊긴 발화에는 영향이 없고 반복 호출도 안전하다.
- **실시간 모델 주의**: 서버 측 턴 감지가 켜진 실시간 모델에서 `interruption.enabled=False`를 주면 세션 시작 시 `ValueError`가 난다. 끼어들기를 끄려면 모델의 서버 감지를 꺼(`turn_detection=None`) 세션 VAD(예: Silero)를 쓰도록 구성해야 한다.
- **설계 요령(일반)**: 불가 발화는 **짧게** 유지(길면 사용자는 답답). 불가 구간 중 사용자 입력은 어떻게 처리할지(버림·보관)를 정책으로 정하고, 필요한 고지는 발화 전체를 불가로 하기보다 **핵심 문장만** 불가로 지정.

## 그림으로 보기
```mermaid
flowchart TD
  U["사용자가 말하기 시작"] --> Q{"현재 발화가<br/>끼어들기 불가?"}
  Q -->|"아니오"| S["AI 중단·듣기"]
  Q -->|"예"| K["AI는 끝까지 말함"]
  K --> D{"discard_audio?"}
  D -->|"True"| X["그 사이 사용자 오디오 버림"]
  D -->|"False"| B["버퍼 보관 후 처리"]
```
```mermaid
sequenceDiagram
  participant A as AI
  participant U as 사용자
  A->>U: 고지 문구 (allow_interruptions=False)
  U->>A: 잠깐만요
  Note over A: 무시하고 계속
  A->>U: 고지 끝. 말씀하세요
```

## 예시
- 통화 녹음 안내·개인정보 동의 문구: `session.say("이 통화는 녹음됩니다...", allow_interruptions=False)`.
- 결제 전 확인 도구: 함수 도구 안에서 `run_ctx.disallow_interruptions()`로 금액 확인 문구를 끝까지 말하게 함.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 끼어들기 불가 | 특정 발화를 끊을 수 없게 함 |
| 끼어들기 전체 비활성 | 세션 내내 사용자가 끊을 수 없음. 사용성 나쁨 |
| [끼어들기](#barge-in) | 기본적으로 사용자가 AI를 멈추게 하는 기능 |
| [맞장구](#backchannel) | 멈추지 않는 것이 맞는 짧은 반응 |

## 더 읽을거리
- [LiveKit Agents: Turns overview — Disabling interruptions](https://docs.livekit.io/agents/logic/turns/) — 4개 층과 force 동작, 직접 읽음.
