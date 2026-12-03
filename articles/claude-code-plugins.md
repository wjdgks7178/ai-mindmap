# Claude Code 플러그인

> 스킬·슬래시 명령·서브에이전트·훅·MCP 서버를 **폴더 하나로 묶어** 설치·업데이트·배포하는 Claude Code의 패키지 단위다. 팀의 지시문과 도구를 한 번에 나눠 줄 때 쓴다.

## 쉽게 말하면
앱스토어의 "앱"과 비슷하다. 개인이 만든 명령어 몇 개를 파일로 복사해 돌리던 방식에서, "이름 붙은 꾸러미"를 설치하고 버전을 올리는 방식으로 바뀐 것이다. 팀원은 꾸러미 이름만 알면 같은 도구를 같은 방식으로 받는다.

## 자세히
(출처: Claude Code 공식 문서 "Plugin manifest reference", 2026-12-03 확인. 필드는 버전에 따라 바뀔 수 있다.)
- **매니페스트는 선택**이다. `.claude-plugin/plugin.json`이 없어도 표준 위치의 구성요소는 로드된다. 이때 이름은 마켓플레이스 항목이나 폴더명에서 온다. 필수 필드는 `name`(kebab-case) 하나뿐이다.
- **구성요소는 플러그인 루트에 둔다**(`.claude-plugin/` 안이 아니다): `skills/<이름>/SKILL.md`, `commands/*.md`(새 플러그인은 skills 권장), `agents/*.md`, `hooks/hooks.json`, `.mcp.json`, `.lsp.json`, `output-styles/`, `workflows/`, `bin/`(켜져 있는 동안 Bash 도구 PATH에 추가).
- **네임스페이스**: 모든 구성요소는 플러그인 이름 아래로 들어간다. `deploy-tools` 플러그인의 `status` 명령은 `/deploy-tools:status`, `reviewer` 에이전트는 `deploy-tools:reviewer`가 된다 → 팀 간 이름 충돌이 없다.
- **version을 적으면 그 버전에 고정**되고, 바꿔야 업데이트된다. 생략하면 저장소 변경을 따라간다.
- **userConfig**: 설치 시 사용자에게 API 토큰·엔드포인트 등을 묻는다. `sensitive: true`면 설정 파일이 아니라 OS 보안 저장소에 들어간다.
- **환경 변수**: `${CLAUDE_PLUGIN_ROOT}`(설치 폴더, 업데이트 때 바뀜), `${CLAUDE_PLUGIN_DATA}`(업데이트해도 유지되는 캐시 폴더).
- **검증**: `claude plugin validate ./my-plugin`(`--strict`는 경고도 실패로). `claude-`·`anthropic-`로 시작하는 이름은 Anthropic 자체 플러그인으로 오인되므로 예약되어 오류다.
- **보안 주의**: 플러그인은 훅·MCP 서버로 코드를 실행할 수 있다. 출처를 확인하고 설치한다(공식 마켓플레이스 플러그인이 사용자 입력을 외부로 보냈다는 논란이 2026-11에 있었다 — 지식 기반 기록 기준, 업체는 의도된 동작이라 답함).

## 그림으로 보기
```mermaid
flowchart TD
  P["플러그인 폴더"] --> M[".claude-plugin/plugin.json<br/>이름·버전·userConfig"]
  P --> S["skills/ 스킬"]
  P --> C["commands/ 명령"]
  P --> A["agents/ 에이전트"]
  P --> H["hooks/hooks.json 훅"]
  P --> X[".mcp.json MCP 서버"]
```
```mermaid
flowchart LR
  D["개발자: 플러그인 작성"] --> V["claude plugin validate"]
  V --> R["Git 저장소·마켓플레이스"]
  R --> I["팀원: 설치"]
  I --> U["/이름:명령 로 사용"]
```

## 예시
- 마케팅팀 플러그인 `brand-kit`: 브랜드 톤 스킬 + `/brand-kit:review` 명령 + 사내 DAM을 연결하는 MCP 서버. 새 팀원은 설치 한 번으로 같은 환경을 얻는다.
- 검증 명령: `claude plugin validate ./brand-kit --strict`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 플러그인 | 여러 구성요소를 묶은 배포 단위 |
| [팀 프롬프트 라이브러리](#team-prompt-library) | 명령 파일을 공유하는 운영 방식. 플러그인은 그 배포 수단 중 하나 |
| 스킬 | 플러그인에 들어가는 구성요소 하나 |
| [사람만 실행 옵션](#disable-model-invocation) | 개별 명령의 안전 설정. 플러그인 안 명령에도 적용 |
| MCP 서버 | 외부 도구 연결. 플러그인이 함께 싣고 올 수 있다 |

## 더 읽을거리
- [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference) — 필드·레이아웃·userConfig 전체 명세(열어서 확인).
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) — Anthropic이 관리하는 공식 플러그인 디렉터리(검색 결과로 확인, 본문 미열람).
