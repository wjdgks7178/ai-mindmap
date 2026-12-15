# Puppeteer MCP

> **Puppeteer MCP**는 MCP(모델 컨텍스트 프로토콜) 서버로, LLM이 **진짜 브라우저를 열어 페이지를 탐색·클릭·입력·스크린샷**할 수 있게 해 주는 도구다. 지금은 원본 저장소가 보관(archived) 상태다.

## 쉽게 말하면
에이전트에게 "손과 눈"을 빌려주는 것과 같다. 코드만 쓰고 "됐겠지"라고 하는 대신, 실제로 화면을 열어 버튼을 눌러 보고 사진을 찍어 확인할 수 있다.

## 자세히
(modelcontextprotocol의 servers-archived 저장소 README 확인 + Anthropic 하네스 글)
- **도구**: `puppeteer_navigate`(URL 열기, 시작 옵션과 위험 인자를 막는 `allowDangerous` 플래그 기본 꺼짐), `puppeteer_screenshot`(전체 페이지 또는 요소, base64 가능), `puppeteer_click`·`puppeteer_hover`(CSS 선택자), `puppeteer_fill`(입력), `puppeteer_select`(셀렉트 박스), `puppeteer_evaluate`(브라우저 콘솔에서 JS 실행).
- **리소스**: `console://logs`(콘솔 출력 전체), `screenshot://<이름>`(캡처한 PNG).
- **설치**: NPX(눈에 보이는 브라우저 창) 또는 Docker(헤드리스 Chromium).
- **상태**: 저장소는 **소유자가 보관(archived)해 읽기 전용**이며 더 이상 업데이트되지 않는다. 이유는 페이지에 없다. 새로 시작한다면 현행 대안(예: Playwright 기반 MCP 서버 등)을 따로 확인할 것(이 글에서 확인하지 않음).
- **안전 주의(README)**: 서버가 내 컴퓨터에서 브라우저를 돌리므로 **로컬 파일과 내부망 IP**에 접근할 수 있다. 민감 데이터 노출에 주의.
- **하네스에서의 쓰임**(Anthropic 글): 에이전트가 사람 사용자처럼 앱을 테스트하도록 브라우저 자동화를 프롬프트하고 Puppeteer MCP로 스크린샷을 남겨 **버그 발견이 크게 개선**됐다. 한계: Puppeteer MCP로는 **브라우저 기본 alert 모달**이 보이지 않아 그것에 의존하는 기능은 버그가 더 많았다.

## 그림으로 보기
```mermaid
flowchart LR
  AG["AI 에이전트"] -->|"MCP 도구 호출"| MS["Puppeteer MCP 서버"]
  MS --> BR["Chromium 브라우저"]
  BR --> APP["내 웹앱"]
  BR -->|"스크린샷·콘솔 로그"| AG
```
```mermaid
sequenceDiagram
  participant A as 에이전트
  participant M as Puppeteer MCP
  A->>M: navigate(localhost:3000)
  A->>M: fill(#email, ...)
  A->>M: click(button)
  A->>M: screenshot("after-login")
  M-->>A: 이미지 + 콘솔 로그
```

## 예시
- 에이전트 지시: "기능 #14를 구현한 뒤 Puppeteer로 로컬 앱에서 로그인→재설정 흐름을 실제로 눌러 보고 스크린샷을 첨부해라. 콘솔 에러가 있으면 고쳐라."
- 보안: 신뢰할 수 없는 URL을 에이전트에게 열게 하지 않고, 개인 파일이 있는 계정에서는 격리 환경을 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Puppeteer MCP | 에이전트가 쓰는 브라우저 조작 도구(MCP 서버) |
| Puppeteer 라이브러리 | 사람이 코드로 브라우저를 제어 |
| Playwright | 비슷한 브라우저 자동화 도구(다른 프로젝트) |
| [브라우저 E2E 테스트](#browser-e2e-for-agents) | 이 도구를 쓰는 활동 |

## 더 읽을거리
- [Puppeteer MCP server (modelcontextprotocol/servers-archived)](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/puppeteer) — 도구·리소스·보관 상태.
- [Effective harnesses for long-running agents (Anthropic)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 하네스에서의 브라우저 테스트.
