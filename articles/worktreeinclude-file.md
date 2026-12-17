# .worktreeinclude 파일

> Claude Code가 새 worktree를 만들 때 **git이 추적하지 않는 파일(`.env` 등)을 자동으로 복사**하도록 프로젝트 루트에 두는 목록 파일. 문법은 `.gitignore`와 같다.

## 쉽게 말하면
새 사무실로 이사할 때 서류(코드)는 클라우드에서 내려받지만, 금고 열쇠(`.env` 비밀 설정)는 따라오지 않는다. `.worktreeinclude`는 "이사할 때 이 열쇠들은 챙겨 가라"는 짐 목록이다.

## 자세히
(Claude Code *worktrees* 문서, 2026-12-17 직접 읽음)
- **왜 필요한가**: worktree는 신선한 체크아웃이라 `.env`, `.env.local` 같은 **gitignore된 파일이 없다**. 그대로면 앱이 설정 없이 뜨지 않는다.
- **동작**: 프로젝트 루트의 `.worktreeinclude`에 패턴을 적으면, 패턴에 맞고 **동시에 gitignore된** 파일만 복사된다. 추적되는 파일은 중복 복사하지 않는다.
- **예**
  ```text
  .env
  .env.local
  config/secrets.json
  ```
- **적용 범위**: git으로 만드는 모든 worktree — `--worktree` 세션, 서브에이전트 worktree, 데스크톱 앱의 병렬 세션.
- **`**/` 패턴 주의**: 통째로 ignore된 디렉터리 안의 파일은 그 디렉터리 자체가 패턴에 맞거나 `**/` 뒤 첫 이름이 경로상의 이름일 때만 복사된다. 안 되면 `vendor/**/config.json`처럼 디렉터리를 이름으로 지정한다.
- **예외**: `WorktreeCreate` 훅으로 생성을 대체하면 `.worktreeinclude`가 처리되지 않으므로 훅 스크립트 안에서 직접 복사한다.
- **보안 해석**: 비밀을 worktree 여러 곳에 복사한다는 뜻이므로 목록은 꼭 필요한 파일만 적는다. 세션이 끝날 때 gitignore 파일은 "변경 있음" 판정에 포함되지 않아 삭제 시 사라질 수 있다(문서).

## 그림으로 보기
```mermaid
flowchart LR
    M["메인 체크아웃: .env, .env.local"] --> I[".worktreeinclude 패턴"]
    I --> F{"gitignore된 파일?"}
    F -->|"예"| C["새 worktree로 복사"]
    F -->|"아니오: 추적 파일"| X["복사 안 함"]
```
```mermaid
flowchart TD
    A["claude --worktree 실행"] --> B["worktree 생성"]
    B --> D[".worktreeinclude 읽기"]
    D --> E["일치 파일 복사"]
    E --> G["세션 시작"]
```

## 예시
- Next.js 앱: `.env.local`을 목록에 넣으면 새 worktree에서도 `npm run dev`가 바로 돈다(의존성 설치는 별도).
- 훅으로 생성을 대체한 경우: 훅 스크립트 안에 `cp "$MAIN/.env" "$DIR/.env"`를 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `.gitignore` | git이 무시할 파일 목록. `.worktreeinclude`는 그중 복사할 파일 |
| [에이전트별 worktree](#worktree-per-agent) | 운영 방식. 이 글은 환경 파일 복사 |
| `.env.example` | 값 없는 견본. 이 글은 실제 값을 복사 |

## 더 읽을거리
- [Run parallel sessions with worktrees (Claude Code)](https://code.claude.com/docs/en/worktrees) — Copy gitignored files into worktrees 절(직접 읽음).
