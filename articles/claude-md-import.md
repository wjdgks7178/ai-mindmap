# CLAUDE.md @import

> CLAUDE.md 안에서 `@path/to/file` 문법으로 다른 파일을 가져오는 기능. 긴 지침을 파일로 나눠 정리하기 좋지만, 가져온 파일도 함께 컨텍스트에 로드되므로 비용은 줄지 않는다.

## 쉽게 말하면
두꺼운 매뉴얼을 장별로 파일을 나눠 목차(CLAUDE.md)에서 "3장은 이 파일" 하고 가리키는 것이다. 정리는 쉬워지지만 목차를 펼치면 모든 장이 한꺼번에 책상 위에 올라온다.

## 자세히
(출처: Claude Code 메모리 문서의 "Import additional files"를 열어 확인, 2026-12-04.)
- **문법**: `@path/to/import`. 가져온 파일은 펼쳐져 그것을 참조하는 CLAUDE.md와 함께 컨텍스트에 로드된다.
- **경로**: 상대·절대 모두 가능. 상대 경로는 작업 디렉터리가 아니라 **임포트를 담은 파일 기준**. 가져온 파일이 다시 가져올 수 있고 **최대 깊이 4단계**.
- **공백이 있는 경로**: 공백 앞에 백슬래시를 붙인다. 따옴표로 감싼 경로는 아예 임포트되지 않는다.
- **코드 블록 제외**: 마크다운 코드 스팬·펜스 코드 블록 안은 파싱하지 않는다. 경로를 문자 그대로 적고 싶으면 백틱으로 감싼다(`` `@README` ``는 임포트되지 않고, 백틱 밖의 `@README`는 임포트).
- **외부 임포트 승인**: 작업 디렉터리 밖 경로로 풀리는 프로젝트 파일의 임포트는 처음 만났을 때 승인 대화상자를 띄운다. 거절하면 비활성 상태가 유지된다(공유 프로젝트에 커밋된 파일로부터 보호). 사용자 범위 파일(`~/.claude/CLAUDE.md`)의 임포트는 직접 쓴 파일이라 대화상자 없이 신뢰한다.
- **worktree 팁**: gitignore된 `CLAUDE.local.md`는 만든 worktree에만 있으므로, 여러 worktree에서 개인 지침을 공유하려면 홈 디렉터리 파일을 임포트한다.
- **비용**: 문서가 명시한다 — 임포트는 긴 파일을 **정리**하는 데 도움이 되지만 컨텍스트 비용을 줄이지 못한다. 줄이려면 [경로 한정 규칙](#path-scoped-rules)이나 [스킬](#skill-on-demand-loading)로 옮긴다.

## 그림으로 보기
```mermaid
flowchart TD
  M["CLAUDE.md"] -->|"@docs/git.md"| G["git.md"]
  M -->|"@docs/style.md"| S["style.md"]
  G -->|"@docs/branch.md"| B["branch.md (깊이 최대 4)"]
  M & G & S & B --> C["모두 컨텍스트에 로드"]
```
```mermaid
flowchart LR
  I["@import"] --> O["정리 ↑"]
  I --> X["컨텍스트 비용 그대로"]
  P["paths 규칙·스킬"] --> Y["필요할 때만 로드 → 비용 ↓"]
```

## 예시
```markdown
# 프로젝트
See @README for overview and @package.json for npm commands.
# 개인 설정
- @~/.claude/my-project-instructions.md
```
경로를 설명만 하려면 백틱: `@README`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| @import | 파일 분리, 항상 함께 로드 |
| [경로 한정 규칙](#path-scoped-rules) | 경로 일치 때만 로드 |
| [스킬 온디맨드 로드](#skill-on-demand-loading) | 호출 때만 본문 로드 |
| [CLAUDE.md 200줄 권장](#claude-md-size-limit) | 길이 관리 원칙 |

## 더 읽을거리
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Import additional files(열어서 확인).
