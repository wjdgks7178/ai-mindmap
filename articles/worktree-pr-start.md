# PR에서 시작하는 worktree

> `claude --worktree "#1234"`처럼 PR(또는 GitLab MR) 번호·URL을 주면 **그 PR의 머리 커밋을 가져와** `.claude/worktrees/pr-1234`에 worktree를 만든다. 리뷰·수정을 내 작업과 분리해 한다.

## 쉽게 말하면
동료가 올린 문서를 검토할 때 내 책상 서류를 치우지 않고, 그 문서만 올려 둘 **별도 책상**을 즉석에서 내주는 것이다.

## 자세히
(Claude Code *worktrees* 문서, 2026-12-17 직접 읽음)
- **사용법**: `claude --worktree "#1234"`. 셸이 `#`을 주석으로 읽지 않도록 **따옴표**로 감싼다. GitHub PR URL, GitLab MR URL(`…/-/merge_requests/123`)도 된다.
- **동작**: `origin`에서 그 변경의 head 커밋을 fetch하고 `.claude/worktrees/pr-<번호>`에 worktree를 만든다. URL에 적힌 호스트·저장소는 무시하고 **`origin`의 호스트로 경로를 고른다.**
  - github.com: `pull/<번호>/head`
  - gitlab.com: `merge-requests/<번호>/head`
  - GitHub Enterprise·자체 호스팅 GitLab: PR URL은 `pull/`, MR URL은 `merge-requests/`, `#번호`는 존재하는 쪽. 둘 다 있고 커밋이 다르면 `Cannot use PR/MR #<번호>` 메시지를 따른다.
- **무인 실행**: fetch가 비밀번호·passphrase·새 SSH 호스트 확인을 요구하면 기다리지 않고 `Error creating worktree: Failed to fetch PR/MR #<번호>`로 종료한다. `ssh-agent`에 키를 올려 두고 새 호스트는 미리 `git fetch`로 등록해 둔다.
- 해석: 리뷰 전용이면 읽기만 하게 하고, 수정은 별도 브랜치로 푸시하는 습관이 안전하다(포크 PR의 브랜치는 직접 푸시할 수 없는 경우가 많음).

## 그림으로 보기
```mermaid
flowchart LR
    A["claude --worktree '#1234'"] --> B["origin에서 PR head fetch"]
    B --> C[".claude/worktrees/pr-1234"]
    C --> D["PR 코드 읽기·테스트"]
```
```mermaid
flowchart TD
    H{"origin 호스트"} -->|"github.com"| G["pull/N/head"]
    H -->|"gitlab.com"| L["merge-requests/N/head"]
    H -->|"그 밖"| O["URL 종류·존재 여부로 선택"]
```

## 예시
```bash
claude --worktree "#482"
# 안에서: "이 PR의 변경 의도와 위험을 요약하고 테스트를 돌려 줘"
```
내 `feature-x` 작업 폴더는 그대로이고, PR 검토는 `pr-482` 폴더에서 진행된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [worktree 기준점](#worktree-base-ref) | 설정으로 분기점을 고름. PR 시작은 특정 PR 커밋 |
| [`--worktree` 플래그](#claude-worktree-flag) | 일반 생성. 이 글은 PR 인자 사용 |
| `gh pr checkout` | 현재 폴더의 브랜치를 바꿈. worktree는 폴더를 분리 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/worktrees) — Branch from a pull request 절(직접 읽음).
