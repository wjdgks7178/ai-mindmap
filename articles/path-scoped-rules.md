# 경로 한정 규칙

> `.claude/rules/` 아래의 규칙 파일에 `paths` 프런트매터를 적어, 해당 경로의 파일을 다룰 때만 규칙이 컨텍스트에 로드되게 하는 Claude Code 기능. 항상 로드되는 CLAUDE.md를 짧게 유지하는 수단이다.

## 쉽게 말하면
주방 규칙은 주방에, 홀 규칙은 홀에 붙여 두는 것이다. 직원이 주방에 들어갈 때만 주방 규칙을 읽으면 되니 입구에 모든 규칙을 도배할 필요가 없다.

## 자세히
(출처: Claude Code 메모리 문서의 "Path-specific rules"를 열어 확인, 2026-12-04.)
- **형식**: 규칙 파일 맨 위 YAML 프런트매터에 `paths:` 목록을 쓴다. 이후 본문이 그 경로의 파일을 다룰 때만 적용된다.
```markdown
---
paths:
  - "src/api/**/*.ts"
---
# API Development Rules
- All API endpoints must include input validation
```
- **로드 시점**: Claude가 일치하는 파일에 Read·Write·Edit 도구를 쓸 때, 또는 단일 파일에 `cat`·`head` 같이 읽기로 치는 Bash 명령으로 볼 때. 심볼릭 링크된 프로젝트 경로로 접근해도 일치한다.
- **패턴 기준**: 프로젝트 규칙은 규칙의 `.claude` 폴더를 포함한 디렉터리, 사용자 규칙은 세션의 기본 작업 디렉터리 기준. 예: `**/*.ts`(어디서든 .ts), `src/**/*`, `/*.md`(기준 디렉터리 바로 아래 .md만), `src/components/*.tsx`.
- **중괄호 확장**: `src/**/*.{ts,tsx}`처럼 여러 확장자. 규칙 하나의 `paths` 목록은 확장 후 패턴 1,000개·4 MiB 예산을 공유한다.
- **프런트매터**: `paths`만 읽히고 다른 필드는 오류 없이 무시되며, 로드 전 프런트매터는 제거된다. `paths`가 없는 규칙은 시작 때 CLAUDE.md와 같은 우선순위로 로드.
- **용도**: 문서가 CLAUDE.md를 200줄 아래로 유지하라며 일부 영역에만 필요한 지시를 경로 한정 규칙으로 옮기라고 권한다([CLAUDE.md 200줄 권장](#claude-md-size-limit)). 작업 절차는 스킬이 더 맞다([스킬 온디맨드 로드](#skill-on-demand-loading)).
- **주의**: git worktree 형제 디렉터리의 파일에는 그 worktree에서 시작하거나 `/cd`로 옮겨야 로드된다.

## 그림으로 보기
```mermaid
flowchart TD
  F["Claude가 src/api/users.ts 편집"] --> M{"paths와 일치?"}
  M -->|"예"| L["API 규칙 로드"]
  M -->|"아니오"| N["로드 안 함"]
```
```mermaid
flowchart LR
  A["항상 로드: CLAUDE.md 200줄 이내"] --> X["컨텍스트"]
  B["paths 규칙: 해당 파일 때만"] --> X
```

## 예시
`.claude/rules/api.md`에 `paths: ["src/api/**/*.ts"]`와 API 규칙을, `.claude/rules/ui.md`에 `paths: ["src/ui/**/*.{ts,tsx}"]`와 UI 규칙을 둔다. API 작업 중에는 UI 규칙이 컨텍스트에 없다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 경로 한정 규칙 | 파일 경로가 맞을 때 로드 |
| [스킬 온디맨드 로드](#skill-on-demand-loading) | 호출·관련성이 있을 때 로드 |
| [CLAUDE.md @import](#claude-md-import) | 나눠 쓰지만 함께 로드 |
| [CLAUDE.md 200줄 권장](#claude-md-size-limit) | 이 기능을 쓰는 이유 |

## 더 읽을거리
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Path-specific rules, 프런트매터(열어서 확인).
