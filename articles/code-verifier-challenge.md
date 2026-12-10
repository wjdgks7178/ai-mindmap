# code_verifier와 code_challenge

> PKCE에서 클라이언트가 만드는 **일회용 비밀 문자열(code_verifier)** 과 그 **해시(code_challenge)** 의 쌍. 인가 요청에는 해시만, 토큰 요청에는 원본을 보낸다.

## 쉽게 말하면
봉투에 도장(해시)을 찍어 보내고, 나중에 도장의 원본 도장 틀(verifier)을 보여 줘야 열어 주는 방식이다. 중간에 봉투를 가로채도 도장 틀이 없으면 못 연다.

## 자세히
(RFC 7636을 직접 읽었다.)
- **code_verifier**: 요청마다 새로 만드는 고엔트로피 난수 문자열. 길이 **43~128자**, 허용 문자는 비예약 URI 문자(`A-Z a-z 0-9 - . _ ~`). 권장 생성법은 난수 32옥텟을 base64url로 인코딩(43자). 최소 **256비트 엔트로피**를 권한다.
- **code_challenge**: verifier에서 파생. **S256**(권장): verifier의 SHA-256 해시를 base64url로 인코딩. **plain**: challenge = verifier(관찰자에게 보호가 없음).
- 클라이언트는 가능하면 **S256을 써야 한다(MUST)**. `code_challenge_method`를 생략하면 plain이 기본값이다. plain은 신규 구현에서 쓰지 말 것(SHOULD NOT).
- S256 시도가 실패했다고 plain으로 **폴백하면 안 된다**: 서버는 S256을 반드시 지원하므로 실패는 서버 결함이나 다운그레이드 공격을 의심해야 한다.
```python
import os, base64, hashlib
v = base64.urlsafe_b64encode(os.urandom(32)).rstrip(b"=").decode()
c = base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b"=").decode()
```
- 오류: 인가 엔드포인트의 `invalid_request`(챌린지 누락·미지원 변환), 토큰 엔드포인트의 `invalid_grant`(verifier 불일치).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant A as 인가 서버
  C->>A: 인가 요청 + code_challenge(S256)
  A-->>C: 인가 코드 (챌린지와 결합 저장)
  C->>A: 토큰 요청 + code + code_verifier
  A->>A: SHA-256(verifier) == 저장된 챌린지?
  A-->>C: 토큰 발급
```

## 예시
모바일 앱이 로그인 시작 때마다 새 verifier를 만들어 메모리에만 보관한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| code_verifier | 비밀 원본(토큰 요청) |
| code_challenge | 해시(인가 요청) |

## 더 읽을거리
- [RFC 7636: PKCE](https://datatracker.ietf.org/doc/html/rfc7636) — 직접 읽음.
