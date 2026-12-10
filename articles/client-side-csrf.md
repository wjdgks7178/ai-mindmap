# 클라이언트 측 CSRF

> 공격자가 통제하는 입력(예: URL 해시)이 **같은 출처의 JavaScript를 움직여 요청을 보내게** 하면, 그 요청에 유효한 토큰이 붙어 **토큰·SameSite 방어를 우회**한다.

## 쉽게 말하면
위조 서류를 직접 내는 대신, 직원(사이트의 스크립트)이 속아서 정식 양식으로 대신 제출하게 만드는 것이다.

## 자세히
(OWASP CSRF 방지 치트시트 직접 확인.)
- 문서: 공격자가 통제하는 입력이 동일 출처 JavaScript의 요청 전송을 좌우하면, 위조 요청이 **유효한 토큰**을 갖는다.
- 완화: 요청에 쓰이는 **입력을 공격자 통제에서 분리**, 입력 **검증**, 또는 **사전 정의된 요청 데이터** 사용.
- 서버 측 토큰 검증만으로는 이런 요청을 막지 못한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["공격자 URL (#hash)"] --> J["사이트 스크립트가 hash로 요청 구성"]
  J --> R["유효 토큰이 붙은 요청"]
```

## 예시
URL 해시의 값을 그대로 fetch 대상 경로에 쓰지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 서버 측 CSRF | 외부 사이트 요청 방어 |
| 클라이언트 측 CSRF | 내부 스크립트 악용 |

## 더 읽을거리
- [OWASP Cheat Sheet: CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — 직접 읽음.
