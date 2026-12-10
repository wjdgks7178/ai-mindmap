# 플랫폼 vs 로밍 인증기

> **플랫폼 인증기**는 기기에 내장된 인증기(예: Windows Hello), **로밍 인증기**는 USB·NFC·Bluetooth로 어디서나 쓰는 보안 키다.

## 쉽게 말하면
집 열쇠(기기에 붙은 것)와 키링처럼 들고 다니는 열쇠(어느 문에서나 쓰는 것)의 차이다.

## 자세히
(MDN과 passkeys.dev 직접 확인.)
- **플랫폼(내장)**: OS·사용자 에이전트에 내장. 예: Windows Hello.
- **로밍(교차 플랫폼)**: 물리 토큰, USB·NFC·Bluetooth, 흔히 "보안 키". 어떤 기기에서 로그인하든 쓸 수 있다. 스마트폰도 [기기 간 인증](#cross-device-authentication)으로 로밍 인증기처럼 쓸 수 있다.
- 능력 확인: `PublicKeyCredential.getClientCapabilities()`가 `userVerifyingPlatformAuthenticator` 등을 알려 준다.
- 로밍 인증기는 기기에 묶인 패스키를 담는 경우가 많다([동기 vs 기기 결합](#synced-vs-device-bound-passkeys)).

## 그림으로 보기
```mermaid
flowchart LR
  P["플랫폼: 기기 내장"] --> A["그 기기에서만 편리"]
  R["로밍: USB/NFC/BLE 키"] --> B["여러 기기에서 사용"]
```

## 예시
직원 보안 정책: 일상 로그인은 플랫폼 인증기, 관리자 계정은 하드웨어 보안 키를 요구.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 플랫폼 | 내장, 편리 |
| 로밍 | 휴대, 기기 간 이동 |

## 더 읽을거리
- [MDN: Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) — 직접 읽음.
- [passkeys.dev: Terms](https://passkeys.dev/docs/reference/terms/) — 직접 읽음.
