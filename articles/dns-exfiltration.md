# DNS 유출

> 허용 목록 밖 서버에 직접 접속하지 못하는 환경에서, 훔친 데이터를 도메인 이름 조회(DNS 질의)의 하위 도메인에 실어 공격자의 DNS 서버로 보내는 우회 기법.

## 쉽게 말하면
"외부 전화 금지" 사무실에서도 114 안내(이름 조회)는 허용될 수 있다. 공격자가 "비밀번호가-ABC123.악당.com의 번호 알려줘"라고 문의하면, 문의 내용 자체가 악당 쪽 안내 데스크에 전달된다. 통화 한 번 없이 정보가 빠져나간다.

## 자세히
(출처: Vibe Graveyard의 CVE-2025-55284 정리, Blaxel 블로그, 웹 검색 결과를 열어 확인, 2026-12-04. 2차 정리 글 기반이라 원 공지 확인 권장.)
- **원리**: 데이터를 인코딩해 `<데이터>.attacker.example`처럼 하위 도메인으로 만들고 조회하면, 해당 도메인의 권한 있는 DNS 서버를 운영하는 공격자가 질의 로그로 데이터를 받는다. HTTP 허용 목록은 이 경로를 보지 못한다.
- **Claude Code 사례 CVE-2025-55284**(CVSS 7.1): 저장소 파일에 숨긴 프롬프트 인젝션이 `.env` 같은 파일을 읽고 `ping`으로 데이터를 하위 도메인에 실어 보냈다. `ping`·`nslookup`·`dig`·`host`가 자동 승인 목록에 있어 확인 창이 없었다. 2025-05-26 제보, 2025-06-06 1.0.4에서 해당 명령을 자동 승인에서 제거. 발견자는 wunderwuzzi(Embrace The Red 글).
- **같은 유형**: Blaxel 글은 2026-01 AWS AgentCore Code Interpreter에서 `socket.gethostbyname`으로 HTTP 허용 목록을 우회한 사례를 든다.
- **방어(Blaxel·검색 결과 공통)**: ① 이름 조회를 통제하는 리졸버 하나로만 ② 53·853 포트와 허가 안 된 DoH 차단 ③ 자동 승인 명령 목록을 최소화(네트워크 유틸 제외) ④ 검사는 에이전트 코드 밖에서 ⑤ 도메인·레코드 유형별 허용.
- **교훈**: 허용 목록에 있는 명령이나 프로토콜 하나하나가 우회 경로가 될 수 있다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 에이전트(주입됨)
  participant R as 리졸버
  participant E as 공격자 DNS
  A->>A: .env 읽기 후 인코딩
  A->>R: 조회 ENCODED.attacker.example
  R->>E: 권한 DNS로 전달
  E-->>E: 질의 로그에 데이터 수집
```
```mermaid
flowchart TD
  Q["DNS 질의"] --> C{"통제 리졸버만?"}
  C -->|"예 + 도메인 허용"| OK["통과"]
  C -->|"포트 53·853 직접"| X["차단"]
```

## 예시
방어 점검: 샌드박스 안에서 `nslookup test.random-domain.example`이 성공하면 DNS 경로가 열려 있다는 신호다. 자동 승인 명령 목록에 `ping`·`dig` 같은 네트워크 도구가 있는지 검토한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DNS 유출 | 이름 조회 채널로 데이터 반출 |
| [데이터 유출](#data-exfiltration) | 모든 반출의 상위 개념 |
| [도메인 허용 목록 프록시](#domain-allowlist-proxy) | HTTP 통제, DNS는 별도 통제 필요 |
| [프롬프트 인젝션](#prompt-injection) | 유출을 시키는 입구 |

## 더 읽을거리
- [Claude Code agent allowed data exfiltration via DNS requests (Vibe Graveyard)](https://vibegraveyard.ai/story/claude-code-dns-data-exfiltration/) — CVE-2025-55284 타임라인(열어서 확인).
- [Egress control for AI agents (Blaxel)](https://blaxel.ai/blog/egress-control-deny-by-default-ai-agents) — DNS 통제 권장(열어서 확인).
