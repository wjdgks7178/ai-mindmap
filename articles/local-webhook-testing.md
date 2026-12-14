# 로컬 웹훅 테스트

> 내 PC에서 만든 웹훅 핸들러는 인터넷에서 접근할 수 없으므로, **터널링 도구나 제공자 CLI로 이벤트를 로컬로 전달**해 테스트한다.

## 쉽게 말하면
집 전화번호를 외부에서 걸 수 없으면 "착신 전환" 서비스로 우리 집 번호로 연결해 주는 것과 같다. 외부 서비스가 보낸 요청을 내 노트북까지 이어 주는 통로가 필요하다.

## 자세히
Stripe 웹훅 문서를 확인했다.
- 등록하는 엔드포인트는 **공개 HTTPS URL**이어야 한다(개발 중 로컬 서버는 HTTP도 가능).
- **터널링**: localhost만 있다면 `ngrok` 같은 도구로 임시 공개 HTTPS URL을 만든다.
- **제공자 CLI**: Stripe CLI의 `stripe login` → `stripe listen --forward-to localhost:4242/webhook`. 실행하면 **서명 비밀 `whsec_…`** 이 출력되므로 핸들러에 설정. (스냅샷/thin 이벤트 옵션과 CLI 버전 요건은 문서 참조.)
- **테스트 이벤트**: `stripe trigger payment_intent.succeeded`로 가짜 이벤트를 발생. 이벤트 전달 상태(Delivered/Pending/Failed)는 대시보드 Workbench에서 확인.
- 점검(문서의 상태 코드 표): 연결 불가 → 도메인 공개 여부, 3xx → 최종 URL 사용, 4xx → POST 허용·접근 제한 확인, 5xx → 앱 로그, TLS 오류 → 인증서·TLS 1.2+, 타임아웃 → 무거운 로직 분리.
- 보안: 터널 URL은 임시로만 쓰고 비밀 키는 환경 변수로. 서명 검증은 로컬에서도 그대로 켜 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  P["제공자 서버"] --> T["터널·CLI"]
  T --> L["localhost 핸들러"]
```
```mermaid
sequenceDiagram
  participant D as 개발자
  participant C as CLI(listen)
  participant H as 로컬 핸들러
  D->>C: listen --forward-to localhost:4242/webhook
  D->>C: trigger 테스트 이벤트
  C->>H: POST + 서명
  H-->>C: 200
```

## 예시
```bash
stripe listen --forward-to localhost:4242/webhook
stripe trigger payment_intent.succeeded
```
- AI에게 핸들러 코드를 짜게 한 뒤, 위 두 줄로 실제 서명이 붙은 이벤트를 받아 검증이 통과하는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 터널(ngrok) | 임시 공개 URL |
| 제공자 CLI | 이벤트를 로컬로 전달·발생 |
| 운영 엔드포인트 | 고정 공개 HTTPS URL |
| [HMAC 서명 검증](#signature-verification-hmac) | 로컬에서도 확인해야 할 것 |

## 더 읽을거리
- [Webhooks (Stripe Docs)](https://docs.stripe.com/webhooks) — 로컬 리스너·트리거.
