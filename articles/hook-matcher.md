# 훅 matcher

> Claude Code 훅 설정에서 어떤 도구 호출에 훅을 걸지 `tool_name`으로 고르는 필터. 이름 목록(`Edit|Write`)이나 정규식으로 쓴다.

## 쉽게 말하면
건물 출입 센서에 "택배 기사만 알려 줘"라고 조건을 걸어 두는 것이다. 모든 출입에 알림이 울리면 곤란하니, 훅도 `Bash`나 `Edit` 같은 특정 도구 호출에서만 작동하게 좁힌다.

## 자세히
(출처: Claude Code 공식 Hooks 문서를 열어 확인, 2026-12-04. 이 글은 문서 앞부분 약 10만 자 범위를 읽었다. 문법은 버전에 따라 바뀔 수 있다.)
- **적용 이벤트**: `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PermissionRequest`, `PermissionDenied`에서 matcher는 `tool_name`과 비교된다.
- **해석 규칙(문서 표)**
  - `"*"`, `""`, 생략 → 모든 도구
  - 글자·숫자·`_`·`-`·공백·`,`·`|`만 있으면 → 정확한 이름 또는 `|`·`,`로 구분한 목록(예: `Edit|Write`)
  - 그 밖의 문자가 있으면 → JavaScript 정규식, **앵커 없이** 검색(`RegExp.test`)
- **함정**: 정규식은 값 어디에서나 맞는다. `Edit.*`는 `Edit`뿐 아니라 `NotebookEdit`에도 맞으므로 전체 일치는 `^Edit$`.
- **MCP 도구**: 이름이 `mcp__<서버>__<도구>`. `mcp__memory__.*`는 memory 서버의 모든 도구, `mcp__.*__write.*`는 어느 서버든 `write`로 시작하는 도구. `mcp__memory`처럼 `.*` 없이 쓰면 정확한 문자열이라 아무것도 맞지 않는다. 플러그인 서버는 `mcp__plugin_<플러그인>_<서버>__<도구>`. 이 이름 규칙이 [도구 이름 공간](#tool-namespacing)의 사례다.
- **도구 이름만 보는 한계**: 인자(예: 명령어 내용)까지 보려면 [훅 if 필드](#hook-if-field)를 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  E["도구 호출 이벤트"] --> M{"matcher가 tool_name과 맞나?"}
  M -->|"맞음"| H["훅 실행"]
  M -->|"안 맞음"| S["훅 건너뜀"]
```
```mermaid
flowchart LR
  A["Edit|Write"] --> A1["목록: Edit 또는 Write만"]
  B["Edit.*"] --> B1["정규식: NotebookEdit도 맞음"]
  C["^Edit$"] --> C1["정확히 Edit만"]
```

## 예시
```json
{"hooks":{"PreToolUse":[
  {"matcher":"Bash","hooks":[{"type":"command","command":"./check-bash.sh"}]},
  {"matcher":"mcp__github__.*","hooks":[{"type":"command","command":"./audit-github.sh"}]}
]}}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| matcher | 도구 이름으로 훅 대상을 고름 |
| [훅 if 필드](#hook-if-field) | 이름+인자까지 권한 규칙 문법으로 좁힘 |
| [PreToolUse 훅](#pretooluse-hook) | matcher가 걸리는 대표 이벤트 |
| [도구 이름 공간](#tool-namespacing) | mcp__서버__도구 이름의 배경 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — Matchers 절(열어서 확인).
