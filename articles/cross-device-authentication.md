# 기기 간 인증

> **한 기기의 패스키(보통 폰)로 다른 기기(보통 노트북)에 로그인**하는 방식. CTAP 하이브리드 전송을 쓴다.

## 쉽게 말하면
노트북 로그인 화면의 QR을 폰으로 찍어 폰의 지문으로 승인하면 노트북이 열리는 것과 같다.

## 자세히
(passkeys.dev 용어집 직접 확인.)
- CDA(Cross-device authentication): 한 기기의 패스키가 다른 기기에서 로그인하도록 하며 **CTAP hybrid transport**를 쓴다.
- 스마트폰이 로밍 인증기처럼 동작한다.
- 동기 패스키가 사용 가능해지는 경로 중 하나로 문서가 언급한다(실시간 동기화·백업 복원·교차 컨텍스트 사용·기기 간 인증).
- 세부 프로토콜(QR, 근접 확인)은 이 글에서 직접 확인하지 못했다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant L as 노트북
  participant P as 폰
  L->>P: QR/근접 신호 (hybrid)
  P->>P: 지문 확인
  P-->>L: 서명 응답
```

## 예시
공용 PC에서 자기 폰의 패스키로 로그인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기기 간 인증 | 다른 기기의 패스키 사용 |
| 동기화 | 같은 계정의 기기들에 패스키 복제 |

## 더 읽을거리
- [passkeys.dev: Terms](https://passkeys.dev/docs/reference/terms/) — 직접 읽음.
