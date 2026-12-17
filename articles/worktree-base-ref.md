# worktree 기준점(baseRef): fresh와 head

> 새 worktree를 **어느 커밋에서 갈라낼지** 정하는 Claude Code 설정 `worktree.baseRef`. `"fresh"`(기본)는 원격 기본 브랜치, `"head"`는 지금 내 로컬 `HEAD`.

## 쉽게 말하면
새 노트를 만들 때 "인쇄된 최신 정본"을 복사해서 시작할지, "내가 지금 연필로 고친 초안"을 복사해서 시작할지 고르는 것이다. 정본에서 시작하면 깨끗하지만 내 미완성 작업은 안 들어 있다.

## 자세히
(Claude Code *worktrees* 문서, 2026-12-17 직접 읽음)
- **`"fresh"` (기본)**: 원격 기본 브랜치(보통 `main`)에서 분기 → 원격과 일치하는 깨끗한 트리.
  - 마지막 fetch가 24시간 넘었으면 기본 브랜치를 fetch(**최대 5초**), 실패하면 로컬에 캐시된 ref 사용.
  - 비밀번호·키 암호·새 SSH 호스트 확인이 필요하면 실패로 간주(터미널 입력을 기다리지 않음).
  - 원격이 없거나 `origin/HEAD`를 못 구하면 현재 로컬 `HEAD`로 대체.
- **`"head"`**: 현재 로컬 `HEAD`에서 분기 → **미푸시 커밋과 기능 브랜치 상태를 그대로** 가져간다. 진행 중인 작업 위에서 서브에이전트를 격리해야 할 때 쓴다. worktree 안에서는 그 worktree의 `HEAD`로 해석된다.
- **설정 예**
  ```json
  { "worktree": { "baseRef": "head" } }
  ```
- **제한**: `baseRef`에 브랜치 이름은 못 넣는다. 특정 기존 브랜치에서 시작하려면 `git worktree add ../x existing-branch`로 직접 만든다.
- **서브에이전트 worktree도 같은 기준**을 쓴다: 기본이면 기본 브랜치에서, `"head"`로 바꿔야 내 작업 위에서 시작.
- 해석: 병렬 작업이 서로 무관하면 `fresh`, 한 기능의 조각들을 나눠 맡기면 `head`가 맞다. `head`는 나중에 합칠 때 같은 기반이라 충돌이 줄지만, 기반 커밋에 버그가 있으면 모두에게 전파된다.

## 그림으로 보기
```mermaid
flowchart TD
    O["원격 main"] -->|"fresh"| W1["worktree: 깨끗한 시작"]
    L["내 로컬 HEAD: 미푸시 커밋 포함"] -->|"head"| W2["worktree: 내 작업 위에서 시작"]
```
```mermaid
flowchart TD
    S["worktree 생성"] --> B{"baseRef"}
    B -->|"fresh"| F["24h 넘으면 fetch 최대 5초"]
    F -->|"실패"| C["캐시된 origin/HEAD"]
    C -->|"없음"| H["로컬 HEAD"]
    B -->|"head"| H
```

## 예시
- 독립적인 버그 3건을 병렬로 고칠 때: 기본값 `fresh`. 각 worktree가 `main`에서 시작.
- 내가 작성 중인 `feature-x`(미푸시)를 서브에이전트 셋이 나눠 테스트·문서·리팩터링할 때: `"baseRef":"head"`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [`--worktree` 플래그](#claude-worktree-flag) | worktree 생성 명령. baseRef는 분기점 설정 |
| [PR에서 시작](#worktree-pr-start) | 특정 PR 커밋에서 분기 |
| [에이전트별 worktree](#worktree-per-agent) | 운영 방식 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/worktrees) — Choose the base branch 절(직접 읽음).
