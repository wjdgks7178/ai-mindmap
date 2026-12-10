# nonce와 재생 공격

> OIDC의 **nonce는 클라이언트 세션을 ID 토큰에 묶어 재생(replay) 공격을 완화**하는 값이며 추측 불가능한 충분한 엔트로피가 필요하다.

## 쉽게 말하면
영수증에 일회용 번호를 적어 두어 같은 영수증을 두 번 쓰지 못하게 하는 것이다.

## 자세히
(OpenID Connect Core 직접 확인.)
- 정의: "클라이언트 세션을 ID 토큰에 연결하고 재생 공격을 완화하는 데 쓰이는 문자열 값".
- 요구: 공격자가 값을 추측하지 못하도록 **충분한 엔트로피**가 있어야 한다(MUST).
- RP는 nonce를 **재생 공격 여부를 확인**해야 한다. 탐지 방식은 RP에 맡겨져 있다.
- 흐름: 인가 요청에 nonce 전송 → 토큰의 `nonce` 클레임과 비교 → 일치하지 않으면 거부.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant R as RP
  participant I as OP
  R->>I: 인가 요청 + nonce
  I-->>R: ID 토큰 (nonce 클레임 포함)
  R->>R: 세션 저장 nonce와 비교
```

## 예시
세션마다 새 nonce를 만들어 서버 세션에 저장하고 토큰 도착 때 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| nonce | 토큰↔세션 결합 |
| state | 요청↔응답 결합 |

## 더 읽을거리
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — 앞부분(ID 토큰 검증 등) 직접 읽음, 뒤 약 186,000자는 미확인.
