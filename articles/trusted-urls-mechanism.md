# Trusted URLs 메커니즘

> AI 에이전트가 **미리 신뢰한 도메인으로만 링크·이미지를 만들거나 열게** 제한하는 방어. 프롬프트 주입으로 비밀을 URL에 실어 공격자 서버로 보내는 유출을 막는다.

## 쉽게 말하면
회사 메신저에서 "등록된 거래처 주소만 클릭 가능"으로 해 두는 것과 같다. 목록에 없는 주소는 만들 수도, 열 수도 없다. 단, 목록 자체가 허술하면(만료된 도메인, 리다이렉트 가능한 사이트) 그 구멍으로 샌다.

## 자세히
(Simon Willison의 markdown-exfiltration 태그 모음, 2026-12-16 확인. 아래는 그 글이 소개한 사례이며 원 보고서는 열어 보지 않았다.)
- **Salesforce AgentForce (2025-09-26)**: CSP 헤더에 **만료된 도메인** `*.my-salesforce-cms.com`이 남아 있어 연구자가 그 도메인을 등록해 리드 데이터를 수집했다. Salesforce는 CSP를 감사·수정하고 에이전트가 **신뢰하지 않는 도메인으로 링크를 생성하지 못하게 하는 "Trusted URLs" 메커니즘**을 추가했다.
- **GitLab Duo (2025-05-23)**: 링크·이미지가 신뢰 도메인만 가리키도록 `isRelativeUrlWithoutEmbeddedUrls()` 함수를 추가. 스트리밍 출력이 XSS 필터를 우회한 문제도 별도로 있었다.
- **CSP 허용 목록 우회**: Microsoft 365 Copilot(EchoLeak, 2025-06-11)은 `*.teams.microsoft.com`의 오픈 리다이렉트로 우회, Superhuman AI(2026-01-12)는 `docs.google.com`의 Google Forms가 GET으로 데이터를 저장해 우회됐다.
- **Claude web_fetch**: 2025-09-10 가져오기를 대화 컨텍스트에 이미 있는 URL로 제한하고 임의 URL 생성을 막았다. 2026-07-15에는 가져온 내용에 포함된 추가 링크로 이동하는 기능을 제거해 중첩 링크 우회를 닫았다(Willison 글의 서술).
- 교훈: 허용 목록은 **와일드카드를 최소화**하고, 만료·리다이렉트·사용자 콘텐츠 호스팅 도메인을 점검하며, 목록을 정기 감사해야 한다. [외부 이미지 차단](#block-external-markdown-images), [언퍼링 끄기](#disable-unfurl-by-default)와 함께 다층으로 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트가 링크·이미지 생성"] --> T{"Trusted URL 목록에 있나?"}
  T -->|"예"| O["표시·열기"]
  T -->|"아니오"| B["차단"]
  W["와일드카드·만료 도메인<br/>오픈 리다이렉트"] -.허점.-> T
```

## 예시
- 허용 목록에 `*.example.com`을 넣을 때 그 하위 도메인 중 사용자 업로드·리다이렉트를 제공하는 곳이 없는지 먼저 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Trusted URLs | 에이전트가 만들 수 있는 URL 제한 |
| CSP | 브라우저가 불러올 수 있는 출처 제한 |
| 이미지 프록시 | 외부 이미지를 서버가 대신 받아 정화 |

## 더 읽을거리
- [Simon Willison — markdown-exfiltration](https://simonwillison.net/tags/markdown-exfiltration/) — 사례 모음.
