# UserInfo 엔드포인트

> OpenID Connect의 UserInfo 엔드포인트는 **액세스 토큰을 제시하면 로그인한 사용자의 정보(이름·이메일 등 "클레임")를 JSON으로 돌려주는** 보호된 API다. 응답의 `sub`는 반드시 ID 토큰의 `sub`와 일치하는지 확인해야 한다.

## 쉽게 말하면
호텔 프런트에서 방 열쇠(액세스 토큰)를 보여 주면 "이 열쇠 주인의 정보"를 알려 주는 창구다. 단, 받은 정보가 처음 확인한 투숙객(ID 토큰의 사용자)과 같은 사람 것인지 한 번 더 대조해야 한다.

## 자세히
(OpenID Connect Core 1.0의 5.3절을 2026-12-14에 읽었다.)
- **정의(OIDC 5.3)**: UserInfo 엔드포인트는 인증된 최종 사용자에 대한 **클레임을 반환하는 OAuth 2.0 보호 자원**이다. OpenID Connect 인증으로 얻은 **액세스 토큰**으로 요청하며 클레임은 보통 이름-값 쌍의 JSON 객체다. 통신은 **TLS를 반드시 써야 한다(MUST)**. HTTP GET과 POST를 모두 지원해야 한다.
- **요청(5.3.1)**: 액세스 토큰은 **Bearer 토큰**으로 보낸다(MUST). **GET + `Authorization` 헤더** 사용을 권장한다. 예: `GET /userinfo` + `Authorization: Bearer SlAV32hkKG`.
- **응답(5.3.2)**: 서명·암호화 응답을 등록 시 요청하지 않았다면 클레임은 **JSON 객체**의 멤버로 반환한다. 표준 클레임(5.1) 외에 추가 클레임도 가능하다. 개인정보 보호를 위해 일부 요청 클레임을 **반환하지 않을 수 있으며 이는 오류가 아니다.** 반환하지 않은 클레임은 null이나 빈 문자열이 아니라 **항목 자체를 생략**해야 한다(SHOULD).
- **`sub` 검증(5.3.2)**: `sub` 클레임은 **항상 반환**되어야 한다(MUST). 토큰 대체 공격 가능성 때문에 UserInfo 응답이 ID 토큰의 사용자와 같은 사용자 것이라는 보장이 없다. 따라서 응답의 `sub`가 **ID 토큰의 `sub`와 정확히 일치하는지 검증해야 하며(MUST), 일치하지 않으면 UserInfo 값을 쓰면 안 된다(MUST NOT).**
- **언제 쓰나(해석)**: ID 토큰에 모든 클레임이 들어 있지 않거나(토큰을 작게 유지) 최신 프로필이 필요할 때 호출한다. 스코프(`profile`, `email` 등)에 따라 받을 수 있는 클레임이 달라진다(스코프-클레임 대응 표는 OIDC 5.4절, 이 지도에서 직접 읽지 않았다).
- **주의**: 이름·이메일은 **바뀔 수 있는 값**이므로 사용자 식별 키로 `sub`를 쓰고 이메일을 키로 쓰지 않는다(일반 보안 지침).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트(RP)
  participant U as UserInfo 엔드포인트
  C->>U: GET /userinfo + Bearer 액세스 토큰
  U-->>C: JSON 클레임 (sub, name, email…)
  C->>C: sub == ID 토큰의 sub ?
```
```mermaid
flowchart LR
  OK["sub 일치"] --> USE["클레임 사용"]
  NG["sub 불일치"] --> DROP["응답 폐기 (MUST NOT 사용)"]
```

## 예시
```bash
curl -H "Authorization: Bearer $ACCESS_TOKEN" https://idp.example.com/userinfo
# {"sub":"248289761001","name":"Jane Doe","email":"jane@example.com"}
```
```python
info = requests.get(userinfo_url, headers={"Authorization": f"Bearer {token}"}).json()
assert info["sub"] == id_token_claims["sub"]
```
- 업무: AI가 만든 로그인 코드에서 UserInfo 응답의 `sub` 대조가 빠졌는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ID 토큰 | 인증 결과를 담은 서명 토큰(로그인 시점 정보) |
| UserInfo | 액세스 토큰으로 추가 클레임을 조회하는 API |
| 액세스 토큰 | 자원 접근 권한 증표 |
| [OIDC](#oidc) | 상위 개념 |

## 더 읽을거리
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — 5.3절 UserInfo Endpoint(직접 읽음).
