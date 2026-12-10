# 발견 가능 자격 증명 (discoverable credential)

> **사용자 ID를 먼저 입력하지 않아도 로그인**할 수 있게, 비밀키와 사용자 정보가 인증기에 저장되는 WebAuthn 크리덴셜. 예전 이름은 resident credential. 패스키는 항상 이 형태다.

## 쉽게 말하면
회원증이 카드 안에 이름까지 들어 있어, 이름을 말하지 않아도 카드를 대면 누구인지 아는 것과 같다.

## 자세히
(MDN과 passkeys.dev 직접 확인.)
| | 비발견형 | 발견형(resident key) |
|---|---|---|
| 비밀키·메타데이터 저장 | RP 서버(암호화, 암호문이 크리덴셜 ID) | 인증기 |
| 로그인 전 사용자명 필요 | 예 | 아니오 |
| 인증기 저장 한도 | 사실상 무제한 | 제한적 |
- 브라우저가 RP의 계정 목록을 보여 줄 수 있어 **자동완성 UI**가 가능하다.
- **패스키는 항상 발견 가능 크리덴셜**이어야 한다(MDN). 생성 시 `residentKey` 옵션으로 제어.
- passkeys.dev 정의: 모든 구성요소(비밀키·user handle)가 인증기에 저장된다.

## 그림으로 보기
```mermaid
flowchart LR
  A["발견형: 인증기에 계정 정보"] --> U["사용자명 입력 없이 로그인"]
  B["비발견형: 서버가 ID 제공"] --> V["먼저 사용자명 필요"]
```

## 예시
패스키 로그인 버튼을 누르면 기기에 저장된 계정 목록에서 선택한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 발견형 | 사용자명 없이 가능 |
| 비발견형 | 사용자명 필요, 저장 한도 없음 |

## 더 읽을거리
- [MDN: Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) — 직접 읽음.
- [passkeys.dev: Terms](https://passkeys.dev/docs/reference/terms/) — 직접 읽음.
