# Agent SDK vs 클라이언트 SDK

> **클라이언트 SDK**는 모델 API를 호출하는 라이브러리라 도구 루프를 직접 짜야 하고, **Agent SDK**는 Claude Code와 같은 에이전트 루프·도구·권한·세션을 라이브러리로 통째로 제공한다.

## 쉽게 말하면
클라이언트 SDK는 자동차 부품(엔진·바퀴)을 사서 직접 조립하는 것이고, Agent SDK는 완성차를 사서 내 서비스에 맞게 개조하는 것이다.

## 자세히
(Anthropic Agent SDK 문서, code.claude.com, 2026-12 기준 직접 읽음)
- **Agent SDK**: "Claude Code를 라이브러리로" 쓰는 것. Claude Code를 구동하는 **같은 도구·에이전트 루프·컨텍스트 관리**를 Python과 TypeScript에서 프로그램으로 쓴다. 내 프로세스에 에이전트를 내장하려는 경우.
- **비교표(문서 요약)**
  | 하고 싶은 일 | 선택 | 얻는 것 |
  |---|---|---|
  | 내 앱에 Claude Code 에이전트 내장 | Agent SDK | 내장 도구·권한·세션·훅을 가진 Claude Code 바이너리 실행 라이브러리 |
  | 터미널에서 대화형 개발·일회성 작업 | Claude Code CLI | 터미널 UI |
  | 내 코드에서 Claude API 직접 호출 | **클라이언트 SDK** | API 직접 접근. **도구 루프를 직접 쓰거나** 베타 Tool Runner에 맡김 |
  | Anthropic이 에이전트를 호스팅 | Managed Agents | 클라우드 샌드박스에서 돌아가는 호스팅 하네스 |
- **Agent SDK 기능**: 내장 도구(파일 읽기·쓰기·편집, 명령 실행, 웹 검색), 훅, 서브에이전트, MCP, 권한, 세션(재개·분기), 스킬·명령·메모리(프로젝트의 `.claude/`와 `~/.claude/`에서 자동 로드), 플러그인.
- **다른 언어에서**: CLI를 서브프로세스로 `-p` 플래그와 `--output-format json`으로 실행하면 같은 루프를 쓸 수 있다.
- **인증 주의(문서 공지)**: 사전 승인이 없으면 제3자 개발자가 자기 제품에서 claude.ai 로그인이나 요금제 한도를 제공할 수 없으므로 **API 키 인증**을 쓴다.
- **브랜딩**: "Claude Code" 이름·그 모방 ASCII 아트는 허용되지 않고 "Claude Agent" 등은 허용.
- **선택 기준(해석)**: 파일·셸을 다루는 코딩형 에이전트는 Agent SDK가 빠르다. 도구가 전부 내 서비스의 API이거나 에이전트 루프를 완전히 통제하려면 클라이언트 SDK + Tool Runner. 운영 부담 없이 호스팅하려면 Managed Agents.

## 그림으로 보기
```mermaid
flowchart TD
    N["필요한 것"] --> Q1{"내 프로세스에 에이전트를 내장?"}
    Q1 -->|"예: 파일·셸 도구 필요"| A["Agent SDK"]
    Q1 -->|"아니오: API만 호출"| C["클라이언트 SDK + 도구 루프"]
    Q1 -->|"호스팅을 맡기고 싶음"| M["Managed Agents"]
```
```mermaid
flowchart LR
    Client["클라이언트 SDK"] --> L1["도구 루프 직접 구현"]
    Agent["Agent SDK"] --> L2["루프·도구·권한·세션 내장"]
```

## 예시
- 사내 코드 리뷰 봇: Agent SDK로 저장소를 읽고 Grep·Read 도구를 쓰는 리뷰어 에이전트를 만든다(서브에이전트·훅 활용).
- 챗봇에서 고객 DB를 조회하는 단순 도구 호출: 클라이언트 SDK의 Tool Runner로 충분.
- 교육 포인트: "API 호출 → 도구 루프 → 에이전트 하네스" 3단계 추상화 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 클라이언트 SDK | API 호출 라이브러리 |
| Agent SDK | 에이전트 루프까지 포함 |
| [SDK vs API](#sdk-vs-api) | 라이브러리와 HTTP API의 차이 |
| [서브에이전트](#subagents) | Agent SDK가 지원하는 기능 |

## 더 읽을거리
- [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 비교표와 기능(직접 읽음).
