# 도메인 허용 목록 프록시

> 샌드박스에서 나가는 모든 인터넷 연결을 샌드박스 밖의 프록시 하나로만 통과시키고, 프록시가 허용 도메인 목록에 있는 곳만 연결해 주는 구조. 기본은 "전부 차단".

## 쉽게 말하면
회사 정문 경비실이다. 직원(에이전트)이 외부로 전화나 택배를 보내려면 반드시 경비실을 거치고, 경비실은 승인된 거래처 명단에 있는 곳만 연결해 준다. 명단에 없는 곳은 사람에게 물어본다.

## 자세히
(출처: Anthropic Claude Code 샌드박싱 글, Blaxel 블로그를 열어 확인, 2026-12-04. Blaxel 글은 업체 블로그라 설계 제안으로 읽는다.)
- **Claude Code의 방식(Anthropic 글)**: 인터넷 접근은 샌드박스 밖 프록시를 통하며 도메인 허용 목록을 적용하고, 새로 요청된 도메인은 사용자 확인을 묻는다.
- **deny-by-default**: 에이전트는 나갈 수 있는 곳이 0개에서 시작하고, 에이전트 종류별로 이름 붙은 허용 목록을 둔다(예: 고객지원 에이전트는 CRM API만, 코딩 에이전트는 Git 호스트와 패키지 저장소만).
- **프록시는 에이전트 코드 밖에**: 생성된 코드가 같은 프로세스 안의 검사를 고치거나 우회할 수 있기 때문이다.
- **허용 도메인은 권한 부여**: 가능하면 HTTP 메서드·경로까지 좁힌다. 읽기 전용 에이전트는 GET·HEAD·OPTIONS만.
- **자격 증명은 프록시에서 주입**: 실제 토큰이 샌드박스에 들어가지 않게 한다(Anthropic 웹 버전의 깃 프록시도 같은 발상).
- **남는 구멍(Blaxel)**: DNS 터널링, 허용된 서비스 자체로의 유출(예: GitHub CLI, 허용된 API 도메인), HTTP 외 프로토콜, 허용 저장소 안의 환각 패키지 이름 설치. 그래서 [DNS 유출](#dns-exfiltration)까지 함께 막고 감사 모드로 먼저 기준선을 만든 뒤 적용하라고 권한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["샌드박스 안 에이전트"] --> P["샌드박스 밖 프록시"]
  P --> L{"허용 목록?"}
  L -->|"예"| I["인터넷"]
  L -->|"아니오"| B["차단 · 기록 · 사용자 확인"]
```
```mermaid
flowchart TD
  D1["1 격리: 마이크로 VM"] --> D2["2 유일한 출구 = 프록시"]
  D2 --> D3["3 DNS도 통제"]
  D3 --> D4["4 비밀은 프록시가 주입"]
  D4 --> D5["5 감사 모드 → 적용"]
```

## 예시
코딩 에이전트 허용 목록: `github.com`, `pypi.org`, `registry.npmjs.org`. 처음 보는 `example-paste.site`로 나가려 하면 차단하고 "이 도메인을 허용할까요?"를 묻는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도메인 허용 프록시 | 도메인 단위로 외부 연결 통제 |
| [bubblewrap·seatbelt](#bubblewrap-seatbelt) | 프록시 강제를 뒷받침하는 OS 격리 |
| [DNS 유출](#dns-exfiltration) | 프록시를 우회하는 대표 경로 |
| [데이터 유출](#data-exfiltration) | 막으려는 위협 |

## 더 읽을거리
- [Claude Code 샌드박싱 (Anthropic)](https://www.anthropic.com/engineering/claude-code-sandboxing) — 프록시·도메인 확인(열어서 확인).
- [Egress control for AI agents (Blaxel)](https://blaxel.ai/blog/egress-control-deny-by-default-ai-agents) — 권장 아키텍처·남는 구멍(열어서 확인).
