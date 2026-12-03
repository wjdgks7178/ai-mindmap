# AI PR 리뷰 자동화

> 풀 리퀘스트(PR)가 열리거나 갱신될 때마다 **AI가 자동으로 코드를 리뷰해 PR에 코멘트를 남기게** 하는 설정이다. GitHub Actions의 `claude-code-action` 같은 액션으로 구성하며, 사람 리뷰 앞에서 1차 검토 역할을 한다. (아래는 Claude Code GitHub Actions 문서 기준)

## 쉽게 말하면
편집부의 **1차 교정자**다. 원고(PR)가 들어오면 교정자가 먼저 오탈자와 논리 구멍에 빨간 펜을 달고, 편집장(사람)은 그 표시를 참고해 최종 판단한다.

## 자세히
(출처: Claude Code 공식 문서 "Claude Code GitHub Actions"를 열어 확인, 2026-12-03. 액션 버전·입력 이름은 바뀔 수 있다.)
- **설치**: 빠른 설정은 Claude Code에서 `/install-github-app`(github.com 저장소만 지원), 수동 설정은 앱 설치 + 시크릿 + 워크플로 파일 복사. **저장소 관리자 권한**이 필요하다. 인증은 시크릿 `ANTHROPIC_API_KEY` 또는 구독용 `CLAUDE_CODE_OAUTH_TOKEN`.
- **두 모드**: **대화형** — `prompt` 입력이 없으면 이슈·PR 댓글에서 `@claude`(트리거 문구)를 기다렸다 응답. **자동화** — `prompt`가 있으면 멘션 없이 어떤 GitHub 이벤트에서도 실행.
- **리뷰 워크플로 예(문서)**: PR이 `opened, synchronize, ready_for_review, reopened`일 때 `code-review` 플러그인 스킬을 실행한다.
```yaml
on:
  pull_request:
    types: [opened, synchronize, ready_for_review, reopened]
jobs:
  review:
    runs-on: ubuntu-latest
    permissions: { contents: read, pull-requests: read, issues: read, id-token: write }
    steps:
      - uses: actions/checkout@v6
        with: { fetch-depth: 1 }
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          plugin_marketplaces: "https://github.com/anthropics/claude-plugins-official.git"
          plugins: "code-review@claude-plugins-official"
          prompt: "/code-review:code-review --comment ${{ github.repository }}/pull/${{ github.event.pull_request.number }}"
          claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'
```
  `--comment`가 없으면 리뷰는 워크플로 로그에만 남는다. `claude_args`의 `--allowedTools`는 인라인 코멘트용 MCP 서버를 켜기 위해 필요하다. 드래프트·닫힌 PR, 자동화·사소한 PR, 이미 Claude 코멘트가 있는 PR은 건너뛴다.
- **실행 주체 검사**: 이슈·PR 이벤트에서 **쓰기 권한이 있는 사용자**만, 그리고 **봇은 `allowed_bots`에 올리지 않으면 거부**(봇 간 무한 루프 방지).
- **보안**: 공개 저장소에서 **포크 PR에는 시크릿이 전달되지 않아** 리뷰가 같은 저장소 브랜치의 PR에서만 돈다. 토큰 권한은 [최소로](#actions-secrets-permissions), 설치되는 GitHub App의 권한 전체를 수락해야 하고 부분 수락은 안 된다(필요 권한만 원하면 커스텀 앱).
- **비용 관리(문서)**: 구체적인 요청, 이슈 템플릿, 짧은 CLAUDE.md, `--max-turns`, 워크플로 타임아웃, 동시 실행 제한. 비용은 **Actions 분 + API 토큰**.
- **한계(일반론)**: AI 리뷰는 **자기 선호 편향**과 "항상 무언가를 찾는" 경향이 있다 → [교차 모델 리뷰](#cross-model-review), [변경 범위 점검](#diff-scope-check)의 `skip style` 지시. 최종 승인은 사람이 한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant D as 개발자
  participant G as GitHub
  participant A as claude-code-action
  D->>G: PR 열기
  G->>A: pull_request 이벤트
  A->>A: 코드 리뷰 스킬 실행
  A->>G: 인라인 코멘트 / 요약 코멘트
  D->>G: 코멘트 확인 후 수정·사람 리뷰
```
```mermaid
flowchart TD
  M["두 모드"] --> I["대화형: @claude 멘션"]
  M --> AU["자동화: prompt 입력 → 이벤트마다 실행"]
```

## 예시
- PR 설명에 "결제 로직 변경"이 있으면 AI 리뷰가 인라인으로 "환불 시 음수 금액 검증이 없음"을 지적 → 사람 리뷰어가 확인 후 수정 요청.
- 교육 활동: 의도적으로 버그를 심은 PR에 AI 리뷰를 돌려 찾은 것·놓친 것을 표로 정리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AI PR 리뷰(자동) | PR 이벤트마다 자동 검토·코멘트 |
| `@claude` 멘션 | 사람이 요청할 때 응답(대화형) |
| 사람 리뷰 | 최종 승인(대체 불가) |
| [SAST](#sast) | 정적 규칙 기반 보안 점검 |
| [브랜치 보호](#branch-protection) | 리뷰·검사를 머지 조건으로 강제 |

## 더 읽을거리
- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions) — 설치, 리뷰 워크플로, 권한, 비용 관리(열어서 확인).
