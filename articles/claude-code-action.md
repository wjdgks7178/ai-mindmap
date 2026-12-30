# claude-code-action

> Claude Code를 **GitHub Actions 워크플로 안에서 실행**하는 공식 액션(`anthropics/claude-code-action`). PR·이슈 댓글에서 `@claude`를 부르거나, `prompt`를 주고 어떤 GitHub 이벤트에서든 자동 실행해 코드 분석·수정·리뷰를 맡긴다.

## 쉽게 말하면
깃허브 저장소에 AI 동료 한 명을 입사시키는 것과 같다. 이슈에 "@claude 이 버그 고쳐 줘"라고 쓰면 동료가 자기 자리(러너)에서 코드를 보고 PR을 올린다. 또는 매일 아침 "어제 커밋 요약해 줘"처럼 일정이 정해진 일을 맡길 수도 있다.

## 자세히
(Claude Code 공식 문서 "Claude Code GitHub Actions"를 직접 읽었고, 리포지터리 README는 랜딩 부분만 읽었다. 문서는 버전 표기와 모델명이 바뀌기 쉬우므로 사용 전 최신 문서를 확인한다.)
- **두 모드(문서)**: `prompt` 입력이 **없으면 대화형** — `@claude`(기본 트리거 문구)가 이슈·PR 댓글, PR 리뷰, 새 이슈 본문·제목에 있을 때 반응. `prompt`가 **있으면 자동화 모드** — 멘션 없이 실행. 스킬(`/skill-name`)을 prompt로 줄 수도 있다.
- **설치**: 빠른 설정은 터미널에서 `claude` 실행 후 `/install-github-app`(github.com 저장소만, 저장소 관리자 필요). 수동 설정은 Claude GitHub App 설치 + 시크릿 + `examples/claude.yml` 복사. 인증 시크릿은 `ANTHROPIC_API_KEY`(입력 `anthropic_api_key`) 또는 구독용 `CLAUDE_CODE_OAUTH_TOKEN`(입력 `claude_code_oauth_token`, `claude setup-token`으로 생성). 조직 전체에는 조직 수준 시크릿이나 워크로드 아이덴티티 연합(OIDC)을 쓴다.
- **권한**: 액션이 쓰는 앱 권한은 Contents·Issues·Pull requests 읽기/쓰기. 공식 앱은 다른 기능 때문에 더 넓은 권한 묶음을 요구하며, 일부만 수락할 수 없다. 최소 권한이 필요하면 직접 만든 GitHub App을 쓴다. 워크플로 예제의 `permissions`에는 `id-token: write`, `actions: read`가 들어 있다(기본 앱 인증에 필요).
- **주요 입력**: `prompt`, `claude_args`(예: `--max-turns`, `--model`, `--allowedTools`), `trigger_phrase`, `plugins`, `settings`, 클라우드 제공자 선택(`use_bedrock`, `use_vertex`, `use_foundry`).
- **누가 실행할 수 있나**: 이슈·PR 이벤트는 트리거한 사용자에게 **쓰기 권한**이 있어야 하고, **봇은 `allowed_bots`에 올리지 않으면 거부**된다(루프 방지). 예약 실행도 마지막으로 cron을 수정한 사용자가 봇이면 목록에 넣어야 한다.
- **CI가 안 도는 문제(문서)**: 기본 `GITHUB_TOKEN`으로 만든 커밋은 워크플로를 일으키지 않는다. 그 토큰을 넘기지 않고 앱으로 인증하거나 커스텀 앱 토큰을 쓴다.
- **비용**: GitHub Actions 분 + API 토큰(구독 토큰이면 구독 사용량). `--max-turns`, 워크플로 타임아웃, 동시 실행 제한, 간결한 `CLAUDE.md`로 줄인다.
- **관련**: 규칙 파일 `CLAUDE.md`를 읽고 따른다. 같은 이름의 다른 제품(코드 리뷰, 클라우드 세션)과 구분한다.

## 그림으로 보기
```mermaid
flowchart LR
  E["이슈·PR 댓글에서 @claude<br/>또는 prompt가 있는 이벤트"] --> A["GitHub Actions 러너"]
  A --> C["claude-code-action<br/>Claude Code 실행"]
  C --> API["Claude API<br/>또는 Bedrock·Vertex·Foundry"]
  C --> R["댓글·커밋·PR 결과"]
```
```mermaid
flowchart TD
  P{"prompt 입력이 있나"} -- 없음 --> I["대화형: 트리거 문구 대기"]
  P -- 있음 --> A["자동화: 바로 실행"]
  A --> W{"트리거한 쪽 검사"}
  I --> W
  W --> X["쓰기 권한·봇 허용 확인"]
```

## 예시
```yaml
on:
  issue_comment: { types: [created] }
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions: { contents: write, pull-requests: write, issues: write, id-token: write, actions: read }
    steps:
      - uses: actions/checkout@v6
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```
- 팀 활용: 이슈에 "@claude 이 오류를 재현하고 고치는 PR을 만들어 줘".
- 교육 활용: 비개발자도 이슈 템플릿으로 요청을 쓰고 AI가 처리하는 흐름을 시연한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| claude-code-action | 내 워크플로에서 도는 Claude Code. 트리거·프롬프트를 내가 정함 |
| Code Review(제품) | 워크플로 파일 없이 PR 자동 리뷰 |
| Claude Code 클라우드 세션 | 별도 클라우드 환경의 세션 |
| [GITHUB_TOKEN permissions](#github-token-permissions) | 이 액션에 줄 권한을 줄이는 설정 |

## 더 읽을거리
- [Claude Code GitHub Actions — 공식 문서](https://code.claude.com/docs/en/github-actions) — 설정, 모드, 권한, 비용, 입력(직접 읽음).
- [anthropics/claude-code-action (GitHub)](https://github.com/anthropics/claude-code-action) — 저장소 소개(랜딩만 읽음).
