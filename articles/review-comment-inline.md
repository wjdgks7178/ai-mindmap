# 인라인 리뷰 코멘트

> AI 코드 리뷰 결과를 한 덩어리 요약이 아니라 **PR의 해당 코드 줄 옆에 코멘트로** 남기는 방식. Claude Code 리뷰 스킬은 `--comment` 플래그와 인라인 코멘트 도구를 허용해야 그렇게 동작한다.

## 쉽게 말하면
선생님이 시험지 맨 아래에 "전체적으로 아쉬움"이라고만 쓰는 것과, 틀린 문제 옆에 빨간 펜으로 바로 적는 것의 차이다. 줄 옆 코멘트는 어디를 고칠지 바로 보인다.

## 자세히
(Claude Code 공식 문서 "Claude Code GitHub Actions"의 스킬 실행 예제를 직접 읽었다. 플래그 이름과 도구 이름은 문서 시점의 값이며 바뀔 수 있다.)
- **문서의 리뷰 워크플로 예**: `pull_request` 이벤트(`opened`, `synchronize`, `ready_for_review`, `reopened`)에서 `code-review` 플러그인을 설치하고 `prompt`에 `/code-review:code-review --comment <저장소>/pull/<번호>`를 준다.
- **두 줄이 위치를 결정한다(문서)**
  - `--comment`: 리뷰를 PR에 남기는 플래그. 문제를 찾으면 문제마다 **인라인 코멘트**, 못 찾으면 **요약 코멘트 하나**.
  - `claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'`: 스킬의 `allowed-tools` 프런트매터에 같은 도구가 있어도 **이 줄이 있어야** 액션이 인라인 코멘트용 MCP 서버를 시작한다고 문서는 말한다.
- **건너뛰는 PR(문서)**: 초안·닫힌 PR, 자동 생성이거나 사소해서 리뷰가 필요 없다고 판단한 PR, 이미 Claude의 코멘트가 있는 PR.
- **권한**: 예제는 `contents: read`, `pull-requests: read`, `issues: read`, `id-token: write`로 시작한다. 코멘트를 쓰는 데 필요한 권한은 앱 인증 쪽에서 처리된다고 읽혔지만 정확한 경계는 문서의 해당 절을 확인한다.
- **운영 팁(해석)**: 인라인 코멘트가 너무 많으면 읽기 피곤하다. 프롬프트에 중요도 기준과 최대 개수를 적고, 팀 규칙은 `CLAUDE.md`에 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  PR["PR 열림·갱신"] --> A["claude-code-action<br/>code-review 스킬"]
  A --> F{"문제 발견?"}
  F -- 예 --> I["줄 옆 인라인 코멘트"]
  F -- 아니오 --> S["요약 코멘트 1개"]
```
```mermaid
flowchart TD
  X["--comment 없음"] --> N["PR에 결과가 안 남을 수 있음"]
  Y["--allowedTools 줄 없음"] --> M["인라인 MCP 서버 미시작"]
```

## 예시
```yaml
prompt: "/code-review:code-review --comment ${{ github.repository }}/pull/${{ github.event.pull_request.number }}"
claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'
```
- 팀 활용: PR을 열면 몇 분 안에 줄 옆 지적이 달려 사람 리뷰어가 큰 설계에 집중한다.
- 교육 활용: 좋은 리뷰 코멘트(구체적, 근거, 대안)를 AI 코멘트로 예시해 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인라인 코멘트 | 코드 줄에 붙는 코멘트 |
| 요약 코멘트 | PR 대화 탭의 한 덩어리 글 |
| [claude-code-action](#claude-code-action) | 이 코멘트를 남기는 액션 |
| [AI 리뷰 비용 관리](#ai-review-cost-control) | 리뷰가 늘수록 커지는 비용 제어 |

## 더 읽을거리
- [Claude Code GitHub Actions — Run a skill](https://code.claude.com/docs/en/github-actions) — 리뷰 워크플로 예와 `--comment`·`claude_args` 설명(직접 읽음).
