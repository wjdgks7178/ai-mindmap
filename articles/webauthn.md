# WebAuthn

> 웹 사이트가 비밀번호 대신 공개 키 암호로 사용자를 인증하게 해 주는 W3C 웹 표준 API. 패스키(passkey)가 웹에서 구현되는 기반 기술이다.

## 쉽게 말하면
자물쇠(공개 키)는 서비스가 갖고, 열쇠(개인 키)는 내 기기 안에 영원히 남는다. 로그인할 때 서비스가 "이 문제에 서명해 보세요"라고 임의의 문제(챌린지)를 내면, 기기가 지문·얼굴 확인 후 열쇠로 서명해 돌려준다. 열쇠가 기기를 떠나지 않으므로 비밀번호처럼 훔치거나 속여서 빼앗을 수 없다.

## 자세히
(MDN Web Authentication API 개요와 W3C WebAuthn Level 3 권고안 앞부분 직접 확인 2026-12. 권고안은 매우 길어 앞 10만 자만 읽었다.)
- **표준 상태**: 조회한 W3C 문서는 WebAuthn Level 3을 2026년 8월 25일 자 W3C Recommendation으로 표시한다. MDN은 이 API가 2021년 9월부터 Baseline "widely available"이라고 한다.
- **역할**: 신뢰 당사자(Relying Party, RP = 서비스 서버)가 인증기(authenticator)에 자격 증명 생성을 요청한다. 인증기는 개인 키를 저장하고 RP는 공개 키를 저장한다. 브라우저(user agent)가 중간에서 접근을 중개한다. 자격 증명은 사용자 동의 하에서만 만들어진다.
- **두 가지 의식(ceremony)**:
  - **등록**: ① 서버가 사용자·RP 정보와 무작위 챌린지(최소 16바이트)를 보냄 ② 웹앱이 `navigator.credentials.create({publicKey})` 호출 ③ 인증기가 동의를 받고 키 쌍을 만들어 공개 키(와 선택적 증명)를 돌려줌 ④ 서버가 챌린지·출처·증명을 검증하고 공개 키를 계정에 저장.
  - **인증**: ① 서버가 새 챌린지와 허용 자격 증명 목록을 보냄 ② `navigator.credentials.get({publicKey})` ③ 인증기가 동의 후 챌린지에 서명 ④ 서버가 저장된 공개 키로 서명, 챌린지, RP ID를 검증.
- **장점(MDN)**: **피싱 저항**(서명이 사이트 출처에 묶여 가짜 로그인 사이트는 통과 못 함), **유출 피해 축소**(서버에는 공개 키만 있어 유출돼도 인증에 못 씀), **비밀번호 공격 없음**(재사용·무차별 대입 불가). HTTPS 같은 보안 컨텍스트에서만 동작한다.
- **인증기 종류**: 브라우저·OS 내장(예: Windows Hello, 생체 인식 가능), 물리 보안 키(USB·NFC·BLE). 플랫폼 인증기는 기기에 내장, 로밍 인증기는 외부 연결. 발견 가능 자격 증명(discoverable, resident key)은 인증기에 저장돼 자동 완성 로그인을 가능하게 하며 패스키는 항상 발견 가능해야 한다.
- **주의(MDN 경고)**: 증명(attestation)은 인증기 출처를 드러내므로 RP는 허용 인증기 목록을 유지하지 않는 편이 좋다. 호출이 대기 중 창이 포커스를 잃으면 취소된다. 서로 다른 출처(iframe)에서는 Permissions Policy 설정이 필요하다.
- **패스키와의 관계**: 패스키는 WebAuthn 자격 증명을 사용자 친화적으로 동기화·관리하는 경험의 이름이고, WebAuthn은 그 아래의 웹 API다. 동기화 여부 차이는 [동기화 vs 기기 고정 패스키](#synced-vs-device-bound-passkeys), 복구는 [패스키 복구 경로 설계](#passkey-recovery-design).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서버 RP
  participant B as 브라우저
  participant A as 인증기
  S->>B: 챌린지 + 옵션
  B->>A: create 또는 get 요청
  A->>A: 사용자 동의·지문 확인
  A-->>B: 공개 키 또는 서명
  B-->>S: 자격 증명
  S->>S: 챌린지·출처·서명 검증
```
```mermaid
flowchart TD
  P["비밀번호: 서버에 비밀 저장"] --> L["유출 시 계정 탈취"]
  W["WebAuthn: 서버에 공개 키만 저장"] --> M["유출돼도 로그인 불가"]
```

## 예시
사이트 보안 설정에서 "패스키 추가"를 누르면 서버가 챌린지를 보내고 브라우저가 `navigator.credentials.create()`를 호출한다. 노트북이 지문 인식을 요청하고 승인하면 공개 키가 서버에 저장된다. 다음 로그인부터는 비밀번호 입력 없이 지문으로 서명한다(MDN 흐름 요약).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WebAuthn | 웹 표준 API(W3C) |
| 패스키 | WebAuthn 기반의 사용자 경험·동기화 개념 |
| FIDO2 | WebAuthn과 CTAP를 묶어 부르는 이름(이번에 확인하지 않은 일반 지식) |
| 비밀번호 + OTP | 공유 비밀 방식, 피싱에 취약 |

## 더 읽을거리
- [Web Authentication API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) — 등록·인증 흐름과 장점(직접 확인).
- [Web Authentication Level 3 (W3C)](https://www.w3.org/TR/webauthn-3/) — 표준 문서(앞부분 확인).
