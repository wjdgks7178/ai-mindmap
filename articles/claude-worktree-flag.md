# claude --worktree

> Claude Code를 **격리된 git 작업 트리(worktree)** 안에서 시작하는 옵션. 세션마다 자기 파일 사본과 브랜치를 가져 여러 세션이 서로의 편집을 덮어쓰지 않는다.

## 쉽게 말하면
한 사무실에서 두 사람이 같은 서류를 동시에 고치면 엉망이 된다. 각자 복사본을 따로 받아 고치고 나중에 합치면 안전하다. `--worktree`는 AI 세션마다 "자기 복사본 책상"을 주는 옵션이다.

## 자세히
Claude Code 문서 *Run parallel sessions with worktrees*(code.claude.com, 열람 2026-12; 버전 숫자는 문서의 v2.1.x 표기):
- **기본 동작**: `claude --worktree feature-auth`(또는 `-w`)는 저장소 루트의 `.claude/worktrees/<이름>/`에 작업 트리를 만들고 새 브랜치 `worktree-<이름>`에서 시작한다. 이름을 생략하면 `bright-running-fox` 같은 이름을 자동 생성. 다른 터미널에서 다른 이름으로 실행하면 두 번째 격리 세션.
- **전제**: git 저장소이며 커밋이 최소 1개 있어야 한다. 처음 쓰는 디렉터리면 `claude`를 한 번 실행해 신뢰 대화상자를 수락해야 한다(`-p` 비대화형은 신뢰 검사 생략).
- **환경 준비**: 새 작업 트리는 새 체크아웃이라 의존성을 설치해야 한다. `.env` 같은 gitignore 파일은 `.worktreeinclude`(`.gitignore` 문법)에 적으면 새 작업 트리로 자동 복사된다.
- **기준 브랜치**: 기본(`worktree.baseRef: "fresh"`)은 원격 기본 브랜치에서 분기, `"head"`는 현재 로컬 HEAD에서 분기. PR로 시작: `claude --worktree "#1234"`(따옴표 필수).
- **정리**: 종료 시 작업이 없으면(미지정 이름 세션) 작업 트리·브랜치를 자동 삭제, 작업이 있으면 유지/삭제를 묻는다. gitignore 파일은 변경으로 세지 않아 삭제 때 잃을 수 있다. `-p` 실행은 자동 정리가 없다.
- **하위 에이전트 격리**: 서브에이전트 프런트매터에 `isolation: worktree`를 쓰면 각자 작업 트리에서 병렬 편집.
- **격리 강제**: 격리 세션은 메인 체크아웃 파일 편집·git 리다이렉트 같은 호출을 차단한다.
- 한계: 같은 `.git`을 공유하므로 완전한 별도 저장소가 아니며, 같은 이름을 삭제 후 재사용하면 이전 브랜치가 덮어써질 수 있다고 문서가 경고한다.

## 그림으로 보기
```mermaid
flowchart TD
  M["메인 체크아웃 main"] --> W1["worktree: feature-auth<br/>브랜치 worktree-feature-auth"]
  M --> W2["worktree: bugfix<br/>브랜치 worktree-bugfix"]
  W1 --> S1["Claude 세션 1"]
  W2 --> S2["Claude 세션 2"]
```
```mermaid
flowchart LR
  E["종료"] --> C{"작업 있음?"}
  C -->|없음| D["자동 삭제"]
  C -->|있음| P["유지/삭제 질문"]
```

## 예시
```bash
claude --worktree feature-auth     # 세션 A
claude --worktree fix-login-bug    # 다른 터미널의 세션 B
```
- 교육 활용: "두 직원에게 각자 복사본을 주는 협업" 비유로 병렬 AI 작업을 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `--worktree` | 파일·브랜치 격리 |
| 서브에이전트 | 한 세션 안에서 일을 나눔 |
| 브랜치 전환 | 같은 폴더에서 파일이 바뀜(동시 작업 불가) |
| [AI 작업 브랜치](#ai-work-branch) | AI가 만든 변경을 따로 두는 규칙 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code docs)](https://code.claude.com/docs/en/worktrees) — 옵션·정리·격리 규칙.
- [Common workflows](https://code.claude.com/docs/en/common-workflows) — 병렬 세션 개요.
