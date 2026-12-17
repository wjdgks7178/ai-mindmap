# 클라이언트 자격 증명 방식 (client credentials grant)

> **사용자 없이 앱(서버) 자신이** 자기 ID·비밀로 인증해 액세스 토큰을 받는 OAuth 방식. 서버 간 호출, 배치 작업, 에이전트의 서비스 계정 접근처럼 "사람의 동의" 단계가 없는 경우에 쓴다.

## 쉽게 말하면
직원 개인이 아니라 **회사 명의 법인카드**로 결제하는 것과 같다. 누가 대신 승인하는 사람이 없고, 카드(클라이언트 ID·비밀)를 가진 회사 자체가 권한 주체다. 그래서 카드를 아무나 갖지 못하게(비밀 보관) 하는 것이 전부다.

## 자세히
(RFC 6749 4.4절, 직접 읽음)
- **용도**: 클라이언트가 **자신이 통제하는 자원**, 또는 인가 서버와 **사전에 합의된 다른 소유자의 자원**에 접근할 때. 그 합의 방식은 명세 범위 밖.
- **제한**: "이 grant는 **기밀(confidential) 클라이언트만** 사용해야 한다(MUST)." 비밀을 안전하게 보관할 수 없는 모바일 앱·브라우저 앱(공개 클라이언트)에는 쓰면 안 된다.
- **요청(4.4.2)**: 토큰 엔드포인트에 HTTP POST, `application/x-www-form-urlencoded`(UTF-8). 필수 `grant_type=client_credentials`, 선택 `scope`. 클라이언트 인증은 3.2.1절을 따르며 예시는 **HTTP Basic 인증 헤더**에 ID·비밀을 담고 본문에는 grant_type만 둔다.
- **응답(4.4.3)**: 200 + JSON(`access_token`, `token_type`, `expires_in`). **리프레시 토큰은 포함하지 않아야 한다(SHOULD NOT)** — 필요하면 다시 같은 방식으로 새 토큰을 요청하면 되기 때문. 오류는 5.2절 형식.
- **에이전트 적용(해석)**: 사람 로그인 없이 도는 백그라운드 에이전트가 사내 API를 호출할 때 흔한 방식이다. 위험은 **비밀의 유출**과 **과한 scope**이므로 비밀은 시크릿 매니저에, 토큰 scope는 최소로, 호출 주체를 로그로 남긴다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant C as 클라이언트(서버/에이전트)
    participant A as 인가 서버
    participant R as 자원 서버
    C->>A: POST /token grant_type=client_credentials (Basic 인증)
    A->>C: access_token (리프레시 토큰 없음)
    C->>R: 액세스 토큰으로 API 호출
```
```mermaid
flowchart LR
    U["사용자 동의 필요?"] -->|"예"| AC["인가 코드 + PKCE"]
    U -->|"아니오, 앱 자체 권한"| CC["클라이언트 자격 증명"]
```

## 예시
```bash
curl -u "$CLIENT_ID:$CLIENT_SECRET" \
  -d "grant_type=client_credentials" -d "scope=reports.read" \
  https://auth.example.com/token
```
야간 배치가 내부 리포트 API만 읽도록 `reports.read` scope를 주는 구성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인가 코드 방식 | 사용자 동의가 있음. 사용자를 대신해 접근 |
| 기밀 vs 공개 클라이언트 | 비밀 보관 가능 여부. 이 grant는 기밀 전용 |
| [OAuth 기초](#oauth-basics) | 전체 틀 |
| API 키 | 정적 비밀. 이 방식은 수명 있는 토큰을 발급 |

## 더 읽을거리
- [RFC 6749 §4.4](https://datatracker.ietf.org/doc/html/rfc6749#section-4.4) — Client Credentials Grant(직접 읽음).
