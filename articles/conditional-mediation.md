# 조건부 중재(자동완성)

> WebAuthn의 `mediation: "conditional"` 옵션. 로그인 화면에서 **패스키를 자동완성 목록에 띄워** 사용자가 아이디 칸을 누르면 저장된 패스키를 고를 수 있게 하는 방식.

## 쉽게 말하면
브라우저가 "이 사이트에서 쓴 계정이 있어요" 하고 아이디 칸 아래에 작은 목록을 띄워 주는 기능의 패스키 버전이다. 팝업이 따로 뜨지 않고 입력창 안에서 조용히 제안한다.

## 자세히
MDN *CredentialsContainer: get()*(열람 2026-12):
- **mediation 값**(기본 `"optional"`): `"silent"`는 UI 없이 가능하면 로그인, 불가하면 `null`로 끝. `"optional"`은 조용히 가능하면 로그인, 아니면 사용자에게 묻기. `"required"`는 항상 사용자에게 묻기. **`"conditional"`**은 **비모달 자동완성 대화상자**를 보이며 사용자가 자격증명을 고를 때까지 약속(promise)이 **대기 상태**로 남고, 대화상자를 닫아도 거부되지 않는다.
- **패스키 자동완성 호출(문서 예)**: 페이지 로드 시 `navigator.credentials.get({ mediation: "conditional", publicKey: publicKeyOptions })`를 부른다(`publicKeyOptions`에 challenge, rpId 등).
- **MDN 페이지가 다루지 않지만 표준 절차(문서 내 구분)**: 아이디 입력칸에 `autocomplete="username webauthn"` 추가, 시작 전에 `PublicKeyCredential.isConditionalMediationAvailable()`로 지원 확인. 이 두 가지는 이 글에서 별도 문서로 확인하지 않은 일반 절차다.
- **이점(제안)**: 사용자가 "패스키로 로그인" 버튼을 누르지 않아도 자동완성에서 고르면 되므로 마찰이 줄고, 발견형 자격증명([패스키는 항상 발견형](#passkey-always-discoverable))이라서 가능하다.
- **설계 주의(제안)**: 페이지에 조건부 요청이 대기 중일 때 다른 `get()`을 부르면 충돌할 수 있어 취소(AbortController)·전환을 처리하고, 패스워드 폴백 경로를 남긴다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant P as 로그인 페이지
  participant B as 브라우저
  P->>B: get({mediation:"conditional"}) 대기
  B-->>P: 아이디 칸에 패스키 제안
  Note over P,B: 사용자가 항목 선택
  B->>P: 자격증명 반환(서명)
```
```mermaid
flowchart LR
  S["silent: UI 없음"] --- O["optional: 필요 시 묻기"] --- R["required: 항상 묻기"] --- C["conditional: 자동완성에 제안"]
```

## 예시
```js
if (await PublicKeyCredential.isConditionalMediationAvailable()) {
  const cred = await navigator.credentials.get({ mediation: "conditional", publicKey: opts });
}
```
```html
<input name="username" autocomplete="username webauthn">
```
- 교육 활용: 사이트 로그인 화면의 자동완성 목록에서 패스키가 보이는지 직접 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| conditional | 자동완성 안의 비모달 제안, 대기 상태 유지 |
| required | 항상 모달로 묻기 |
| silent | UI 없이 시도 |
| [패스키 발견형](#passkey-always-discoverable) | 조건부가 가능한 전제 |

## 더 읽을거리
- [CredentialsContainer.get() (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/get) — mediation 값과 패스키 자동완성.
