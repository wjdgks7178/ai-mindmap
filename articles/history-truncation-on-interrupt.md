# 끼어들기 시 기록 자르기

> 끼어들기 시 기록 자르기(history truncation)는 사용자가 AI의 말을 끊었을 때 **AI가 실제로 말한(=사용자가 들은) 부분까지만 대화 이력에 남기고 나머지를 지우는 처리**다. 이렇게 해야 모델이 "내가 이미 한 말"과 "사용자가 실제로 들은 말"을 혼동하지 않는다.

## 쉽게 말하면
상담원이 "환불은 영업일 기준 3일, 다만 카드사에 따라…" 하고 말하는 도중 손님이 끊었다. 손님은 "3일"까지만 들었다. 상담원이 "아까 말씀드렸듯 카드사에 따라 다르다고…"라고 하면 손님은 처음 듣는 이야기라 혼란스럽다. 이력에는 **손님 귀에 들어간 부분만** 남겨야 한다.

## 자세히
(OpenAI Realtime "Interruption and Truncation" 가이드 직접 읽음, LiveKit 'Turns overview' 내용, 2026-12-11. 구현 세부는 제품별로 다르다.)
- **문제**: LLM은 응답 텍스트를 한꺼번에 생성하지만 TTS 재생은 시간이 걸린다. 사용자가 중간에 끊으면 **생성된 전체 텍스트가 이력에 들어가 있어도 사용자는 앞부분만 들은** 상태다.
- **LiveKit**: 끼어들기가 발생하면 에이전트는 말을 멈추고 대화 기록을 **사용자가 실제로 들은 부분까지 잘라** 이후 맥락에 반영한다.
- **OpenAI Realtime API**
  - **WebRTC·SIP**: 서버가 재생된 출력 오디오를 추적해 **자동으로 잘라 준다.**
  - **WebSocket**: 클라이언트가 재생을 관리하므로 직접 해야 한다. 순서: ① `input_audio_buffer.speech_started`에서 재생을 즉시 중단하고 그 항목의 큐 오디오를 버리며 **사용자가 들은 밀리초**를 기록 ② `conversation.item.truncate`로 `item_id`(끊긴 어시스턴트 항목), `content_index`(오디오 부분 번호, 보통 0), `audio_end_ms`(재생된 길이)를 전송.
  - VAD가 응답을 중단시키면 서버가 응답을 취소하고 `response.done`을 `status: cancelled`로 보낸다. 완료 확인용이며 **재생 중단·잘라내기는 이 이벤트를 기다리지 않고** 한다.
  - **전사 주의**: 모델이 전사와 오디오를 정밀하게 정렬하지 못해, 자르면 안 들은 부분의 **전사를 제거**할 뿐 "잘린 전사"를 만들어 주지는 않는다.
- **실무 함정(커뮤니티 보고, 확인 필요)**: 서버는 클라이언트(예: 전화망) 재생 버퍼를 못 보므로 재생 길이를 클라이언트가 계산해야 한다. `audio_end_ms`가 실제 길이를 넘으면 오류가 나므로 상한을 두어야 한다는 보고, 자른 뒤에도 늦게 도착한 오디오 조각을 무시해야 한다는 팁이 있다.
- **왜 중요한가**: 이력 정확성은 이후 답의 일관성뿐 아니라 **감사 기록**(고객에게 무엇을 안내했는지)에도 영향을 준다. [끼어들기 불가 발화](#uninterruptible-speech)로 지정하면 애초에 자를 일이 줄어든다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant M as 모델
  participant C as 클라이언트
  participant U as 사용자
  M->>C: 긴 응답 오디오 스트림
  C->>U: 재생 중 (1.5초 재생)
  U->>C: 말 시작 (끼어들기)
  C->>C: 재생 중단, 들은 시간 기록
  C->>M: truncate(audio_end_ms=1500)
  M->>M: 안 들은 부분 이력에서 제거
```
```mermaid
flowchart LR
  A["생성된 전체 응답"] --> B["사용자가 들은 앞부분"]
  A --> C["안 들은 뒷부분"]
  C -->|"삭제"| D["이력에는 앞부분만"]
```

## 예시
- WebSocket 클라이언트 구현: `{"type":"conversation.item.truncate","item_id":"item_1234","content_index":0,"audio_end_ms":1500}` (공식 예시).
- 사용자가 "방금 마지막 뭐라고 했어?"라고 물을 때, 자르기가 되어 있으면 모델이 들린 부분을 기준으로 답한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기록 자르기 | 이력을 들은 부분까지만 남김 |
| [끼어들기](#barge-in) | 말을 멈추는 동작 자체 |
| 컨텍스트 압축 | 긴 이력을 요약해 줄임(목적이 다름) |
| [끼어들기 불가 발화](#uninterruptible-speech) | 아예 끊기지 않게 함 |

## 더 읽을거리
- [OpenAI Realtime conversations — Interruption and Truncation](https://developers.openai.com/api/docs/guides/realtime-conversations) — 절차와 필드, 직접 읽음.
- [LiveKit Agents: Turns overview](https://docs.livekit.io/agents/logic/turns/) — 끼어들기 시 이력 자르기, 직접 읽음.
