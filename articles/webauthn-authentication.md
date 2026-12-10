# WebAuthn 인증 의식

> 로그인 때 **서버가 챌린지를 보내고, 인증기가 비밀키로 서명한 응답을 서버가 공개키로 검증**하는 절차(`navigator.credentials.get()`).

## 쉽게 말하면
은행이 새 확인 번호를 불러 주면, 고객이 자기 도장으로만 찍을 수 있는 서명을 돌려주고 은행이 맡겨 둔 자물쇠로 확인하는 방식이다.

## 자세히
(MDN 문서 직접 확인.)
1. 서버가 챌린지와 (선택) 허용 크리덴셜 ID 목록을 보낸다.
2. `navigator.credentials.get({publicKey: {challenge, rpId, allowCredentials, userVerification: "required"}})`.
3. 사용자 동의 후 인증기가 챌린지에 서명해 assertion을 돌려준다.
4. 서버가 **등록 때 저장한 공개키로 서명 검증, 챌린지 일치, RP ID 일치**를 확인한다.
- 서명은 출처(origin)에 묶이므로 [피싱 사이트](#webauthn-origin-binding)에서는 쓸 수 없다.
- 자동 완성 UI(조건부 get)는 `mediation: "conditional"`과 입력란 `autocomplete="username webauthn"`을 쓰고 `allowCredentials`는 생략한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서버
  participant B as 브라우저
  participant A as 인증기
  S->>B: 챌린지
  B->>A: get()
  A-->>B: 서명(assertion)
  B->>S: 서명 전달
  S->>S: 공개키로 검증
```

## 예시
로그인 입력란 자동완성에서 계정을 고르면 get() 흐름이 실행된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인증 | 서명 검증으로 로그인 |
| 비밀번호 | 비밀 값을 서버에 보냄 |

## 더 읽을거리
- [MDN: Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) — 직접 읽음.
