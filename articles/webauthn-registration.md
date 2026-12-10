# WebAuthn 등록 의식

> 사용자가 새 계정에 패스키를 만들 때 **서버가 옵션과 챌린지를 보내고, 인증기가 키 쌍을 만들어 공개키를 돌려주는** 절차(`navigator.credentials.create()`).

## 쉽게 말하면
은행에서 새 금고 열쇠를 만들 때, 은행(서버)이 일회용 확인 번호를 주고 고객의 열쇠 기계(인증기)가 열쇠를 만들어 자물쇠(공개키)만 은행에 맡기는 것과 같다.

## 자세히
(MDN Web Authentication API 문서 직접 확인.)
1. 서버(RP)가 사용자·RP 정보와 **챌린지**(무작위 16바이트 이상, 서버 생성 암호학적 난수)를 보낸다.
2. 클라이언트가 `navigator.credentials.create({publicKey: {...}})` 호출. 옵션에 `rp`, `user`, `pubKeyCredParams`(예: `alg: -7`)가 있다.
3. 사용자 동의 후 인증기가 **키 쌍을 만들고** 공개키와 선택적 증명(attestation)을 `PublicKeyCredential`로 돌려준다.
4. 클라이언트가 서버로 전달. 5. 서버가 **챌린지 일치, 출처 일치, 서명·증명 체인 유효성**을 검증하고 **공개키를 저장**한다.
- 서버는 인증기 허용 목록을 유지하려 하지 말라고 문서가 경고한다.
- HTTPS(보안 컨텍스트)에서만 동작. 창 포커스를 잃으면 호출이 취소된다.
- JSON 교환을 위해 `PublicKeyCredential.parseCreationOptionsFromJSON()` 사용을 권장.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서버 RP
  participant B as 브라우저
  participant A as 인증기
  S->>B: 옵션 + 챌린지
  B->>A: create()
  A-->>B: 공개키 + 증명
  B->>S: 크리덴셜 전달
  S->>S: 검증 후 공개키 저장
```

## 예시
신규 가입 화면에서 "패스키 만들기"를 누르면 이 절차가 실행된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 등록 | 키 쌍 생성, 공개키 서버 저장 |
| [인증](#webauthn-authentication) | 챌린지에 서명해 본인 확인 |

## 더 읽을거리
- [MDN: Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) — 직접 읽음.
