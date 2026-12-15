# ngrok 터널

> ngrok는 내 컴퓨터에서 돌고 있는 로컬 서버를 **공개 HTTPS URL로 임시 노출**해 주는 터널링 도구다. 웹훅처럼 외부 서비스가 내 로컬 서버를 호출해야 할 때 개발·테스트용으로 쓴다.

## 쉽게 말하면
집 안 전화(로컬 서버)에 외부에서 걸려 오는 번호(공개 URL)를 임시로 연결해 주는 착신 전환 서비스다. 개발이 끝나면 전환을 끊는다.

## 자세히
ngrok 시작 문서(2026-12-15 열람)와 Stripe 웹훅 문서를 확인했다.
- **하는 일**: "한 명령으로 localhost를 공개 URL에 올린다." 로컬 앱 공유, 웹훅 테스트, 로컬 백엔드를 대상으로 하는 모바일 앱 테스트에 쓴다. 문서는 운영용으로 API 보호, 온프레미스 웹훅 수신, AI Gateway를 통한 모델 호출 라우팅도 언급한다.
- **시작 절차**: ① ngrok 설치(macOS는 `brew install ngrok`, Linux·Windows는 사이트에서 내려받기) ② 대시보드에서 **authtoken** 복사 ③ `ngrok config add-authtoken <토큰>` ④ `ngrok http <포트>`로 터널 시작. 공개 URL은 로컬 에이전트 API(`GET http://127.0.0.1:4040/api/endpoints`)의 `url` 필드로 프로그램에서 읽을 수 있다.
- **웹훅 테스트에서의 위치**: Stripe 문서는 공개 HTTPS URL이 없는 로컬 서버를 위해 ngrok 같은 **터널링 도구로 임시 공개 URL**을 만들어 테스트하라고 안내하고, 또는 `stripe listen --forward-to localhost:4242/webhook`로 URL 없이 전달받는 방법도 제시한다. 등록된 웹훅 엔드포인트는 **공개 접근 가능한 HTTPS URL**이어야 한다.
- **이 문서에서 확인하지 못한 것**: 무료 플랜의 URL 임시성, 4040 포트의 브라우저 검사 화면, 보안 주의사항은 이 페이지에 없었다. FAQ·가격 페이지를 확인한다.
- **보안 주의**(일반 원칙, 이번에 출처 미확인): 터널은 내 컴퓨터의 서버를 인터넷에 노출한다. ① 테스트가 끝나면 터널을 종료 ② 웹훅 서명 검증을 켜서 위조 요청 방어([재전송과 타임스탬프](#replay-attack-timestamp)) ③ 민감 데이터가 든 개발 서버는 노출하지 않기 ④ authtoken을 저장소에 커밋하지 않기([gitignore로 비밀 제외](#gitignore-secrets)).
- 한계: 터널 URL은 재시작하면 바뀔 수 있어(플랜에 따라 다름) 제공자 설정을 갱신해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["외부 서비스(웹훅 발신)"] --> U["ngrok 공개 HTTPS URL"]
  U --> T["ngrok 터널"]
  T --> L["내 컴퓨터 localhost:포트"]
```
```mermaid
flowchart TD
  S["터널 사용 절차"] --> S1["설치·authtoken 등록"]
  S1 --> S2["ngrok http 포트"]
  S2 --> S3["공개 URL을 웹훅 설정에 등록"]
  S3 --> S4["테스트 후 터널 종료"]
```

## 예시
```sh
ngrok config add-authtoken $NGROK_TOKEN
ngrok http 4242
# 출력된 https://xxxx.ngrok... URL + /webhook 을 웹훅 엔드포인트로 등록
```
- 대안: 제공자 CLI의 포워딩 기능(`stripe listen --forward-to ...`)은 공개 URL 없이 로컬로 이벤트를 전달한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ngrok 터널 | 로컬 서버를 공개 URL로 노출 |
| 제공자 CLI 포워딩 | 공개 URL 없이 로컬로 전달(제공자 전용) |
| 배포 | 실제 서버에 올려 영구 URL 확보 |
| [웹훅 전달 디버그](#webhook-delivery-debug) | 전달 실패 원인 점검 |

## 더 읽을거리
- [ngrok — Getting started](https://ngrok.com/docs/getting-started/) — 설치와 터널 시작.
- [Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks#test-webhook) — 터널과 CLI 전달.
