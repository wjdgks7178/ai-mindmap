# 오픈 리다이렉트

> 오픈 리다이렉트는 **웹 앱이 사용자 입력(URL 파라미터)을 그대로 이동 목적지로 쓰는 취약점**이다. 신뢰받는 도메인 링크가 공격자 사이트로 사용자를 보내는 다리 역할을 한다.

## 쉽게 말하면
회사 안내데스크가 "이 쪽지에 적힌 곳으로 모셔다 드리겠습니다"라며 **쪽지 내용을 확인하지 않고** 손님을 데려다 주는 것이다. 공격자가 쪽지에 사기꾼의 주소를 써 두면 손님은 회사 직원이 안내했다고 믿고 따라간다.

## 자세히
(OWASP "Unvalidated Redirects and Forwards" 치트시트 직접 읽음, 2026-12-12.)
- **예**: `response.sendRedirect(request.getParameter("url"))` 같은 코드. 공격 링크 `http://example.com/example.php?url=http://malicious.example.com`은 **신뢰 도메인으로 시작**하므로 사용자가 눈치채기 어렵다.
- **위험**: ① **피싱** — 도메인이 원래 사이트라 더 믿음직해 보여 자격 증명 탈취. ② **접근 통제 우회** — 서버 측 forward 변형에서 검사를 통과한 뒤 권한이 없는 기능으로 보내진다.
- **안전한 대안**: 가능하면 리다이렉트 자체를 피하기 → 사용자가 목적지를 못 정하게 하기 → **짧은 이름/ID를 서버가 URL로 매핑**(가장 강력, 단 ID 열거 방지) → 로컬 경로만 허용하는 프레임워크 헬퍼(`LocalRedirect`, `IsLocalUrl`) → 외부가 필요하면 **허용 목록** → 외부 이동은 **목적지를 보여 주고 확인받는 경고 페이지**.
- **함정**: 접두·접미 문자열 비교는 위험 — URL을 **파싱해 스킴·정규 호스트·유효 포트**를 허용 목록과 비교. userinfo(`https://good.com@evil.com`)와 오해 소지 호스트명 거부. **검증한 URL 그대로** 리다이렉트(검증 후 변형 금지). PHP `header()` 뒤에는 `exit` 필요. 오래된 프레임워크는 보호가 없을 수 있다.
- **CSP·AI와의 관계**: 허용된 도메인에 오픈 리다이렉트가 있으면 [CSP 허용 목록](#csp-allowlist-hygiene)의 구멍이 되어 유출 경로로 쓰일 수 있다. AI 에이전트의 링크 처리에서도 허용 도메인 악용의 한 유형이다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant V as 피해자
  participant S as 신뢰 사이트
  participant E as 공격자 사이트
  V->>S: 링크 클릭 (url=공격자 주소)
  S-->>V: 302 리다이렉트 (검증 없음)
  V->>E: 가짜 로그인 화면
```
```mermaid
flowchart TD
  I["사용자가 준 목적지"] --> A{"허용 목록·매핑 검증"}
  A -->|통과| R["리다이렉트"]
  A -->|실패| X["거부 / 경고 페이지"]
```

## 예시
- 로그인 후 `?next=/mypage` 같은 파라미터: `/`로 시작하는 로컬 경로만 허용하고, `//evil.com`·`https://…`는 거부.
- 이메일 추적 링크에서 외부 이동을 서버가 ID→URL로만 매핑.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 오픈 리다이렉트 | 입력으로 정한 URL로 이동시키는 취약점 |
| SSRF | 서버가 내부 요청을 대신 보내게 하는 공격 |
| XSS | 페이지에 스크립트를 주입 |
| [CSP 허용 목록](#csp-allowlist-hygiene) | 허용 도메인 내 리다이렉트가 우회 경로가 됨 |

## 더 읽을거리
- [Unvalidated Redirects and Forwards — OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) — 위험·대안·함정, 직접 읽음.
