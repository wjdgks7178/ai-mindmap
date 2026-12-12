# WebRTC

> WebRTC(Web Real-Time Communication)는 브라우저와 모바일 앱이 **플러그인 없이 실시간으로 음성·영상·데이터를 직접 주고받게 하는** 표준 기술이다. 음성 AI 에이전트에서 사용자의 마이크 소리를 낮은 지연으로 서버에 보내고 AI의 음성을 받아 재생하는 길로 널리 쓰인다.

## 쉽게 말하면
전화 교환원을 거치지 않고 **두 사람이 직접 통화선을 잇는** 방식이다. 다만 서로의 주소를 알려 주는 "연결 주선 단계"(시그널링)는 앱이 직접 해야 하고, 방화벽 때문에 직접 연결이 안 되면 중계 서버(TURN)를 거친다.

## 자세히
MDN WebRTC API 문서(열어 확인):
- **구성 요소**: `RTCPeerConnection`(연결), `MediaStream`/`MediaStreamTrack`(오디오·비디오 트랙), `getUserMedia()`(카메라·마이크 접근), `RTCDataChannel`(임의 이진 데이터 채널, WebSocket과 비슷하게 설계).
- **시그널링**: WebRTC는 연결 협상용 신호 교환 방식을 정의하지 않는다. 앱이 **SDP offer/answer**(코덱 등 세션 설명)와 **ICE 후보**(가능한 네트워크 주소)를 주고받아야 한다. 문서는 서로 제안·응답자 역할을 유연하게 바꾸는 **perfect negotiation** 패턴을 권한다.
- **NAT·방화벽 통과**: **ICE**가 최적 경로를 찾고, **STUN**이 자기 공인 주소를 알려 주며, 직접 연결이 불가능하면 **TURN**이 트래픽을 중계한다. 코드에서는 `iceServers`로 지정한다.
- **음성 AI에서의 의미(일반 지식)**: 서버 경유 HTTP·WebSocket보다 실시간 오디오 전송에 적합해 지연을 줄이기 쉽다. 음성 에이전트 플랫폼들이 브라우저 클라이언트용으로 WebRTC를 지원하는 경우가 많다(제품별 지원 여부는 각 문서 확인).
- **주의**: 모바일·사내망에서는 TURN이 필요한 경우가 흔해 인프라 비용이 생긴다. 브라우저 호환성은 adapter.js 같은 도구로 보완(문서).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 사용자 브라우저
  participant S as 시그널링 서버(앱이 구현)
  participant B as AI 음성 서버
  A->>S: SDP offer
  S->>B: SDP offer
  B->>S: SDP answer
  S->>A: SDP answer
  A-->>B: ICE 후보 교환
  A<<->>B: 오디오 스트림 (직접 또는 TURN 중계)
```
```mermaid
flowchart TD
  C["연결 시도"] --> D{"직접 경로 가능?"}
  D -- 예 --> P["P2P 연결 (STUN으로 주소 파악)"]
  D -- 아니오 --> T["TURN 서버가 중계"]
```

## 예시
- 웹사이트에 "음성으로 문의하기" 버튼: 브라우저가 `getUserMedia`로 마이크를 열고 WebRTC로 AI 음성 서버와 연결해 양방향 대화를 한다.
- 점검: 사내 Wi-Fi에서 연결이 안 되면 TURN 서버 설정과 방화벽 UDP 허용을 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WebRTC | 실시간 미디어·데이터를 직접 주고받는 표준 |
| WebSocket | 서버와 양방향 텍스트·이진 메시지(미디어 특화 아님) |
| HTTP 스트리밍 | 단방향 위주, 지연 더 큼 |
| [음성 에이전트](#voice-agent) | WebRTC를 전송 수단으로 쓸 수 있는 응용 |

## 더 읽을거리
- [WebRTC API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API) — 구성 요소, 시그널링, ICE·STUN·TURN(열어 확인)
