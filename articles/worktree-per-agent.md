# 에이전트별 worktree

> AI 에이전트(또는 Claude Code 세션) **하나마다 git worktree를 하나씩 배정**해, 여러 에이전트가 같은 저장소에서 동시에 일해도 파일이 서로 덮어쓰이지 않게 하는 방식.

## 쉽게 말하면
요리사 세 명이 한 도마에서 동시에 썰면 서로 부딪힌다. 각자 도마(작업 폴더)를 주되 **냉장고(저장소 기록)는 함께** 쓰게 하면 부딪히지 않고, 완성된 요리는 같은 주방에 모인다. worktree가 "각자의 도마"다.

## 자세히
(git-worktree 공식 문서, Claude Code *Run parallel sessions with worktrees* 문서 — 2026-12-17 직접 읽음)
- **git 쪽 사실**: linked worktree는 자기만의 `HEAD`·인덱스·파일을 갖고, 객체 DB와 `refs/`(브랜치·태그)는 공유한다. 한 worktree에서 한 커밋은 다른 곳에서도 보인다. 같은 브랜치를 두 worktree에 체크아웃하려 하면 거부된다(`--force`로 우회 가능하나 비권장).
- **Claude Code 쪽**: `claude --worktree feature-auth`(또는 `-w`)는 기본적으로 `.claude/worktrees/<name>/`에 새 브랜치 `worktree-<name>`을 만들고 거기서 세션을 시작한다. 다른 터미널에서 다른 이름으로 또 실행하면 두 번째 격리 세션이 된다. 이름을 생략하면 `bright-running-fox` 같은 이름을 자동 생성.
- **서브에이전트도 격리**: "에이전트마다 worktree를 써"라고 요청하거나, 커스텀 서브에이전트 frontmatter에 `isolation: worktree`를 쓴다.
- **격리 강제**: worktree 세션에서는 메인 체크아웃의 파일을 `Edit`·`Write`하거나 메인으로 향하는 git 명령을 실행하는 것을 막는다. 단, `cp`나 셸 리다이렉션 같은 비-git 방식은 막지 못하는 경로가 있다고 문서가 명시한다.
- **운영 주의**: 새 worktree는 신선한 체크아웃이므로 의존성은 다시 설치해야 하고(`.env`는 `.worktreeinclude`로 복사), `.claude/worktrees/`는 `.gitignore`에 넣는다. worktree 승인 규칙·플러그인은 메인과 공유된다.
- **한계**: 격리하는 것은 **파일 편집**뿐이다. 같은 DB·포트·외부 서비스는 여전히 공유되어 충돌할 수 있다(해석).

## 그림으로 보기
```mermaid
flowchart TD
    R["저장소 .git: 기록·브랜치 공유"] --> W1["worktree A: 에이전트 1 / worktree-auth"]
    R --> W2["worktree B: 에이전트 2 / worktree-bugfix"]
    R --> W3["worktree C: 서브에이전트 / 임시"]
    W1 --> M["PR로 main에 합치기"]
    W2 --> M
    W3 --> M
```
```mermaid
sequenceDiagram
    participant U as 사용자
    participant C as claude -w auth
    participant F as .claude/worktrees/auth
    U->>C: 실행
    C->>F: worktree + 브랜치 생성
    C->>F: 편집·커밋
    U->>C: 종료
    C-->>U: 변경 있으면 유지/삭제 질문
```

## 예시
```bash
claude --worktree feature-auth     # 터미널 1
claude --worktree fix-login-bug    # 터미널 2
```
두 세션이 각각 인증 기능과 로그인 버그를 동시에 고친 뒤 PR 두 개를 올린다. 서브에이전트에는 `isolation: worktree`를 지정한 `refactorer`를 둘 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [git worktree](#git-worktree) | git의 기능. 이 글은 에이전트에 적용한 운영 방식 |
| [서브에이전트](#subagents) | 한 세션 안에서 일을 쪼갬. worktree는 파일 격리 |
| 저장소 복제(clone) | 기록까지 통째로 복사. worktree는 기록 공유 |
| [한 브랜치 한 worktree](#worktree-one-branch-rule) | 같은 브랜치를 두 곳에 못 연다는 규칙 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/worktrees) — --worktree, 격리 강제, 서브에이전트(직접 읽음).
- [git-worktree 문서](https://git-scm.com/docs/git-worktree) — add·list·remove·prune, 공유 데이터(직접 읽음).
