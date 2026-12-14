# AI 작업 전용 브랜치

> AI에게 코드 수정을 맡길 때 **전용 브랜치(예: `ai/<작업명>`)를 따로 만들어** 그 안에서만 일하게 하는 방식. 마음에 안 들면 브랜치를 버리면 되고, 마음에 들면 검토 후 합친다.

## 쉽게 말하면
미술 작품을 수정시킬 때 원본 위에 직접 그리게 하지 않고 **복사본**에 그리게 하는 것과 같다. 복사본이 마음에 들면 원본과 바꾸고, 아니면 복사본만 버린다.

## 자세히
(Claude Code 공식 문서 "Common workflows"와 "Checkpointing"을 2026-12-14에 읽었다. 브랜치 이름 규칙 `ai/...`은 이 지도의 제안이다.)
- **절차(제안)**
  1. 먼저 현재 작업을 커밋하거나 stash한다([편집 전 커밋](#commit-before-ai-edit)).
  2. `git switch -c ai/<작업명>`으로 전용 브랜치를 만든다.
  3. AI에게 그 브랜치에서 작업을 맡긴다.
  4. [변경 diff를 검토](#review-ai-diff)하고 테스트한다.
  5. 합격이면 `main`에 PR·merge, 불합격이면 `git switch main && git branch -D ai/<작업명>`.
- **병렬 작업은 worktree(문서)**: Claude Code는 `claude --worktree <이름>`으로 **별도 체크아웃 + 별도 브랜치**의 격리된 세션을 만든다. 같은 명령을 다른 이름으로 다른 터미널에서 실행하면 병렬 세션이 서로의 편집과 충돌하지 않는다. 저장소에 최소 한 개의 커밋이 필요하다.
- **왜 도움이 되나(문서와 해석)**: Claude Code의 체크포인트는 Bash 변경·서브에이전트 편집 등을 못 되돌릴 수 있고 Git을 대체하지 않는다고 문서가 밝힌다([체크포인트의 한계](#tool-checkpoint-limits)). 브랜치로 격리하면 어떤 변경이 일어나도 `main`은 영향받지 않는다.
- **원칙**: 브랜치 하나에 목적 하나. 큰 목표는 여러 브랜치로 나눠 각각 검토할 수 있는 크기로 유지한다.
- **정리**: 합친 뒤 브랜치와 worktree를 삭제해 지저분함을 막는다.

## 그림으로 보기
```mermaid
flowchart TD
  M["main (안전)"] --> B["ai/작업명 브랜치"]
  B --> W["AI가 수정"]
  W --> R["diff 검토·테스트"]
  R -- "합격" --> PR["PR/merge → main"]
  R -- "불합격" --> X["브랜치 삭제"]
```
```mermaid
flowchart LR
  T1["터미널 1<br/>worktree feature-auth"] --- T2["터미널 2<br/>worktree bugfix"]
  T1 --> I["서로 편집 충돌 없음"]
  T2 --> I
```

## 예시
```bash
git switch -c ai/refactor-login
claude                     # 이 브랜치에서 작업
git diff main...ai/refactor-login
```
```bash
claude --worktree feature-auth   # 격리된 병렬 세션
```
- 교육 소재: "AI를 쓸 때도 안전한 실험실(브랜치)을 따로 둔다"는 개발 안전 습관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 작업 브랜치 | 같은 폴더에서 브랜치만 전환 |
| worktree | 브랜치마다 별도 폴더로 동시에 열어 둠 |
| 체크포인트 | 세션 내 되감기. 브랜치와 다른 층의 안전망 |
| [편집 전 커밋](#commit-before-ai-edit) | 브랜치를 만들기 전의 첫 단계 |

## 더 읽을거리
- [Common workflows (Claude Code)](https://code.claude.com/docs/en/common-workflows) — worktree로 병렬 세션(직접 읽음).
- [Checkpointing (Claude Code)](https://code.claude.com/docs/en/checkpointing) — Git 대체가 아님(직접 읽음).
