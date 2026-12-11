# 거짓 끼어들기

> 거짓 끼어들기(false interruption)는 음성 AI가 **기침·소음·배경 대화를 사용자의 말로 오인해 말을 멈췄지만, 실제로는 전사된 단어가 하나도 없는** 상황이다. 좋은 시스템은 멈췄다가 **멈춘 곳부터 다시 이어 말한다**.

## 쉽게 말하면
상담원이 안내하는 중에 옆 사람이 재채기를 했다. 상담원이 놀라 말을 멈췄다가, 손님이 아무 말도 안 하자 "계속 말씀드리면..." 하고 이어 가는 장면이다. 소리만 났지 말이 없었으니 멈춘 것은 오탐이다.

## 자세히
(LiveKit Agents 'Turns overview' 문서 직접 확인, 2026-12-11. 파라미터는 LiveKit 기준이며 다른 프레임워크는 이름이 다를 수 있다.)
- **정의(문서)**: 프레임워크가 사람 음성 같은 오디오를 감지해 에이전트를 끊었지만 **전사 결과가 비어 있는** 경우, VAD 기반 끼어들기의 오탐으로 본다.
- **복구 설정**: `resume_false_interruption`(기본은 멈춘 곳에서 이어 말하는 것으로 문서에 서술), `false_interruption_timeout`(끼어든 뒤 단어 없이 침묵이 이 시간 지속되면 거짓으로 판정; 문서 예시는 파이썬 2.0초, Node.js 2000ms, 기본값은 명시되지 않음).
- **이벤트**: 사용자가 `false_interruption_timeout` 동안 침묵하고 전사가 없으면 `agent_false_interruption`이 발생하며 이어 말하기가 시작된다.
- **끼어들기 모드**: `"vad"`는 음성 시작·종료 신호만으로 판정. `"adaptive"`는 에이전트가 말하기 시작한 직후엔 VAD 신호를 끼어들기로 보지 않고, 적응형 감지기가 **맞장구([backchannel](#backchannel))가 아닌 진짜 끼어들기**라 판단할 때만 켠다. LiveKit Cloud와 개발 모드(STT 사용 시)의 기본값이고, 자체 호스팅은 직접 지정해야 한다.
- **문턱값**: `min_duration`(몇 초 이상 말해야 끼어들기로 볼지), `min_words`(STT 사용 시 최소 단어 수; 0 초과는 실제 말 내용 필요). 문서에 기본값은 없다.
- **트레이드오프(일반)**: 문턱을 높이면 거짓 끼어들기는 줄지만 진짜 끼어들기에 늦게 반응한다. 이어 말하기는 **듣던 사람이 이미 놓친 부분**이 있을 수 있어 문장 처음부터 다시 말할지 정책이 필요하다.
- 같은 문제를 가리키는 소음 억제·반향 제거(에코)는 입력 품질을 높여 오탐 자체를 줄인다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant N as 소음·기침
  participant V as VAD
  participant A as 에이전트
  A->>A: 안내 말하는 중
  N->>V: 사람 소리 같음
  V->>A: 끼어들기 신호 → 발화 일시정지
  Note over A: 전사 비어 있음, 침묵 2초
  A->>A: agent_false_interruption → 이어 말하기
```
```mermaid
flowchart TD
  S["음성 감지"] --> T{"전사에 단어 있음?"}
  T -->|"예"| R["진짜 끼어들기<br/>발화 종료·듣기"]
  T -->|"아니오"| W["timeout 동안 대기"]
  W --> C["거짓 끼어들기<br/>멈춘 곳부터 재개"]
```

## 예시
- 사용자가 통화 중 키보드를 두드리거나 기침해도 AI가 영영 멈추지 않고 곧 이어서 안내.
- 설정 예: `turn_handling = {"interruption": {"false_interruption_timeout": 2.0, "resume_false_interruption": True}}`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 거짓 끼어들기 | 소리는 났지만 단어가 없는 오탐 |
| [끼어들기](#barge-in) | 실제 사용자 발화로 AI를 멈추게 하는 기능 |
| 맞장구([backchannel](#backchannel)) | "네" 같은 짧은 반응. 멈출 필요 없음 |
| [턴 감지](#turn-detection) | 사용자 말의 끝을 판단 |

## 더 읽을거리
- [LiveKit Agents: Turns overview](https://docs.livekit.io/agents/logic/turns/) — 거짓 끼어들기 설정과 이벤트, 직접 읽음.
