# 도구 이름 공간

> 도구 이름에 서비스·자원 접두어(`asana_projects_search`)를 붙여, 도구가 수십 개로 늘어도 에이전트가 올바른 것을 고르게 하는 이름 규칙.

## 쉽게 말하면
회사 대표번호 안내를 떠올려 보자. "검색 담당이요" 하면 어느 부서인지 모르지만, "인사팀 검색 담당"·"재무팀 검색 담당"이라 하면 바로 구분된다. 도구 이름 앞에 부서명(서비스·자원)을 붙이는 것이 이름 공간이다. 에이전트는 이름과 설명만 보고 고르므로, 이름이 곧 안내 데스크다.

## 자세히
(출처: Anthropic Engineering "Writing tools for agents", MCP 도구 명세를 열어 확인, 2026-12-04)
- **왜 필요한가**: 여러 MCP 서버를 한꺼번에 연결하면 `search`처럼 흔한 이름이 겹친다. 이름만으로 어느 서비스의 도구인지 가려야 한다.
- **두 단위**: 서비스별(`asana_search`, `jira_search`), 자원별(`asana_projects_search`, `asana_users_search`).
- **접두어 vs 접미어**: 글은 이 선택이 도구 사용 평가에 "무시 못 할 영향"을 주며 모델마다 다르다고 한다. 구체 수치는 없다 → 정답을 외우지 말고 **내 평가로 시험**한다.
- **MCP 쪽 사실**: 명세상 `name`은 서버 안에서 유일한 식별자이고 `title`은 사람용 이름이다. 서버 간 충돌 방지는 클라이언트 몫이다. 예컨대 Claude Code는 `mcp__<서버>__<도구>` 형태로 서버 이름을 자동 접두한다(이 세션의 도구 이름도 같은 방식).
- **Claude API 문서**: 도구 `name`은 정규식 `^[a-zA-Z0-9_-]{1,128}$`를 따라야 한다. 문서도 여러 서비스·자원에 걸친 도구는 서비스 접두어(`github_list_prs`, `slack_send_message`)를 권하며, 도구 검색(tool search) 사용 시 특히 중요하다고 한다(2026-12-04 확인).
- **부수 효과**: 이름이 업무의 자연스러운 구분과 맞으면 도구 수·설명 길이가 줄어 컨텍스트가 절약되고 오호출 위험도 준다(글의 주장).
- **실무 규칙**: 일관된 구분자(`_`), 같은 자원은 같은 접두어, 동사는 맨 뒤(`..._search`)로 통일하면 정렬·시험이 쉽다.

## 그림으로 보기
```mermaid
flowchart LR
  M["모델 요청: 프로젝트 검색"] --> Q{"이름 구분"}
  Q -->|"search"| X["어느 서비스? 모호"]
  Q -->|"asana_projects_search"| A["Asana 프로젝트 도구 선택"]
  Q -->|"jira_issues_search"| J["Jira 이슈 도구"]
```
```mermaid
flowchart TD
  S["서비스 asana"] --> R1["자원 projects"]
  S --> R2["자원 users"]
  R1 --> V1["asana_projects_search"]
  R2 --> V2["asana_users_search"]
```

## 예시
나쁜 예: 두 MCP 서버가 각각 `search`, `get`, `create`를 노출 → 모델이 엉뚱한 서버를 부름.
좋은 예: `crm_contacts_search`, `crm_deals_create`, `wiki_pages_search`.
접두어/접미어 비교 실험은 같은 과제 세트로 `crm_contacts_search` 대 `search_crm_contacts`를 돌려 정확도·호출 수를 기록하면 된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이름 공간 | 이름 접두어로 도구를 구분 |
| [도구 설명 작성법](#tool-description-design) | 설명문으로 사용 시점·형식을 알림 |
| [도구 통합](#consolidate-tools) | 도구 수 자체를 줄여 겹침을 없앰 |
| [Tool Use](#tool-use) | 도구 호출 기본 메커니즘 |

## 더 읽을거리
- [Claude API: Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — name 규칙, 네임스페이스 권장(열어서 확인).
- [Writing tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — "Namespacing your tools" 절(열어서 확인).
- [MCP Tools 명세](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) — name·title·오류 처리 규정(열어서 확인).
