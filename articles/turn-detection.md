# 턴 감지

> 턴 감지(turn detection, 끝점 감지 endpointing)는 음성 AI가 **사용자가 말을 끝냈는지, 잠깐 쉬는 것뿐인지 판단해 응답을 시작할 시점을 정하는 기술**이다. 너무 빠르면 말을 끊고, 너무 느리면 답이 굼뜬다.

## 쉽게 말하면
전화 상담원이 "음... 그러니까 제가 어제..." 하며 말을 고르는 손님의 말을 끊고 "네 알겠습니다!" 하면 실례다. 반대로 손님이 끝냈는데 3초나 가만히 있으면 답답하다. 침묵의 길이만이 아니라 **말의 뜻과 억양**을 보고 "이제 끝났구나"를 알아차리는 것이 턴 감지다.

## 자세히
(LiveKit Agents 'Turns overview' 문서와 pipecat-ai/smart-turn README 직접 읽음, 2026-12-11. 수치는 프로젝트 문서 기준.)
- **단순형: VAD 침묵**: [음성 활동 감지](#voice-activity-detection)로 "일정 시간 소리가 없으면 끝"으로 본다. 빠르고 단순하지만 말을 고르는 사람을 끊고, 기다림을 늘리면 모든 응답이 느려진다.
- **LiveKit의 5가지 모드**: ① **턴 감지 모델**(권장 기본값; 말의 의미와 음향 특성으로 끝을 예측, VAD 위에 얹음) ② `"vad"`(최소 지연이 필요하거나 모델이 지원 안 하는 언어) ③ `"stt"`(AssemblyAI·Deepgram Flux처럼 전사기에 내장된 끝점 감지 사용) ④ `"realtime_llm"`(실시간 모델의 서버 측 감지) ⑤ `"manual"`(푸시투토크처럼 코드로 턴 경계 제어).
- **지연 범위**: 끝점 판단까지 기다리는 시간의 하한·상한(`min_delay`, `max_delay`)을 정하고, 파이썬에서는 동적 끝점 감지로 그 범위 안에서 지연을 조절한다.
- **Pipecat Smart Turn v3.2**: 음성 파형을 직접 보는 오픈소스(BSD-2) 모델. Whisper Tiny 기반에 선형 분류기를 얹은 약 800만 파라미터. 입력은 16kHz 모노 PCM 최대 8초(현재 턴 전체를 넣도록 권장), 23개 언어. 추론은 일부 CPU에서 10ms, 대개 클라우드에서 100ms 미만(표준 Pipecat Cloud 인스턴스에서 약 65ms). CPU용은 int8 약 8MB. **Silero 같은 가벼운 VAD와 짝**을 이뤄 침묵이 감지됐을 때만 돌고, 사용자가 다시 말하면 새 조각이 아니라 **턴 전체**에 대해 다시 돈다.
- **트레이드오프(일반)**: 의미 기반 모델은 말을 덜 끊지만 추론 비용·언어 지원 한계가 있다. 한국어 등 지원 여부는 사용하는 모델마다 확인해야 한다.
- **연관**: 사용자가 AI 발화 중에 말하는 상황은 [끼어들기](#barge-in)가, 소음에 잘못 멈추는 것은 [거짓 끼어들기](#false-interruption)가 다룬다.

## 그림으로 보기
```mermaid
flowchart LR
  A["사용자 음성"] --> V["VAD<br/>침묵 감지"]
  V --> T{"턴 감지 모델<br/>끝났나?"}
  T -->|"예"| R["LLM 응답 시작"]
  T -->|"아니오"| W["계속 듣기"]
```
```mermaid
sequenceDiagram
  participant U as 사용자
  participant D as 턴 감지
  participant L as LLM
  U->>D: 제가 어제... (쉼)
  D-->>D: 미완성 → 대기
  U->>D: 주문 취소하고 싶어요.
  D->>L: 끝 → 응답 요청
```

## 예시
- 콜센터 음성 봇: 숫자(주문번호)를 말하다 멈추는 고객이 많아 모델 기반 턴 감지로 중간 끊김을 줄임.
- 푸시투토크 앱: `manual` 모드로 버튼을 떼는 순간을 턴 끝으로 지정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 턴 감지 | 사용자가 말을 끝냈는지 판단 |
| [VAD](#voice-activity-detection) | 소리 유무만 판단, 턴 감지의 재료 |
| [끼어들기](#barge-in) | AI가 말하는 중 사용자가 말을 시작할 때 처리 |
| 맞장구([backchannel](#backchannel)) | "네", "음" 같은 짧은 반응, 턴이 아님 |

## 더 읽을거리
- [LiveKit Agents: Turns overview](https://docs.livekit.io/agents/logic/turns/) — 모드·파라미터, 직접 읽음.
- [pipecat-ai/smart-turn (GitHub)](https://github.com/pipecat-ai/smart-turn) — 오디오 기반 턴 감지 모델, 직접 읽음.
