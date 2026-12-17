# 서브에이전트 정의 파일

> Claude Code에서 서브에이전트는 **YAML 머리말(frontmatter) + 마크다운 본문**으로 된 파일 하나로 정의한다. 머리말은 설정, 본문은 그 서브에이전트의 시스템 프롬프트다.

## 쉽게 말하면
신입 직원의 "직무 기술서"다. 이름·언제 불러야 하는지·쓸 수 있는 도구를 위에 적고, 아래에 일하는 방식을 적는다.

## 자세히
(Claude Code 문서 *Sub-agents*, 2026-12 기준 직접 확인)
```markdown
---
name: code-reviewer
description: Reviews code for quality and best practices
tools: Read, Glob, Grep
model: sonnet
---
You are a code reviewer. ...
```
- **필수 필드**: `name`(고유 식별자, 최대 256자, `:` 불가), `description`(Claude가 **언제 위임할지** 판단하는 근거, 짧게). 필드 이름은 대소문자 구분 camelCase, 모르는 필드는 오류 없이 무시된다.
- **선택 필드**: `tools`, `disallowedTools`, `model`(sonnet·opus·haiku·fable·모델 ID·inherit), `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`(user·project·local), `background`, `effort`(low~max), `isolation: worktree`, `color`, `initialPrompt`.
- **위치와 우선순위**(높은 쪽이 이김): 관리형 설정(조직) > `--agents` CLI JSON(세션) > `.claude/agents/`(프로젝트) > `~/.claude/agents/`(내 모든 프로젝트) > 플러그인 `agents/`. 하위 폴더도 재귀 탐색하며 **정체성은 파일명이 아니라 `name`** 이다.
- **본문 = 시스템 프롬프트**: 서브에이전트는 이 본문과 작업 디렉터리 같은 기본 환경 정보만 받고 Claude Code의 기본 시스템 프롬프트는 받지 않는다.
- **작성 요령(해석)**: description에 "~할 때 사용"처럼 트리거 조건을 구체적으로, 본문에는 역할·절차·출력 형식·금지사항을 적고, 필요한 최소 도구만 부여 → [도구 제한](#subagent-tool-allowlist).
- **CLI 정의**: `claude --agents '{"code-reviewer": {"description": "...", "prompt": "...", "tools": ["Read"], "model": "sonnet"}}'`에서 `prompt`가 본문 역할.

## 그림으로 보기
```mermaid
flowchart TD
    F["서브에이전트 파일 .md"] --> Y["머리말: name·description·tools·model"]
    F --> B["본문: 시스템 프롬프트"]
    Y --> R["언제·어떤 권한으로 호출?"]
    B --> W["어떻게 일하나"]
```
```mermaid
flowchart LR
    M["관리형 설정"] --> C["--agents"] --> P[".claude/agents"] --> U["~/.claude/agents"] --> L["플러그인"]
```

## 예시
- `.claude/agents/test-runner.md`: description "코드 변경 후 테스트를 실행하고 실패 요약", tools `Bash, Read`, model haiku → 저렴한 모델로 반복 작업 격리.
- 교육 포인트: 역할별 서브에이전트 파일을 팀 저장소에 커밋해 모두가 같은 도우미를 쓰게 하기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 서브에이전트 정의 파일 | 하위 에이전트의 역할·권한 |
| 스킬(Agent Skills) | 작업 절차를 담은 재사용 지침(메인 컨텍스트에서 로드) |
| CLAUDE.md | 프로젝트 전반 지침 |
| [서브에이전트](#subagents) | 개념 전반 |

## 더 읽을거리
- [Create custom subagents (Claude Code 문서)](https://code.claude.com/docs/en/sub-agents) — 필드 표·위치·우선순위(직접 읽음).
