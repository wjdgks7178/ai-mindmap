# 서브에이전트 정의 위치 우선순위

> 같은 이름의 서브에이전트가 여러 곳에 정의돼 있으면 **더 높은 우선순위 위치의 것이 이긴다.** Claude Code 문서의 순서: ① 관리형 설정(조직 전체) → ② `--agents` CLI 플래그(현재 세션) → ③ `.claude/agents/`(현재 프로젝트) → ④ `~/.claude/agents/`(내 모든 프로젝트) → ⑤ 플러그인의 `agents/`(플러그인이 켜진 곳).

## 쉽게 말하면
회사 규정 > 팀 규칙 > 개인 메모 순서와 같다. 이름이 같은 규칙이 겹치면 조직 규정이 팀 규칙을 이기고, 팀 규칙이 내 개인 메모를 이긴다. 다만 세션 한정 임시 지시(CLI 플래그)는 조직 규정 바로 아래에서 프로젝트 파일보다 먼저 적용된다.

## 자세히
(Claude Code 문서 "Custom subagents"를 2026-12-18에 직접 읽음)
| 우선순위 | 위치 | 범위 |
|---|---|---|
| 1(최고) | 관리형 설정(Managed settings) | 조직 전체 |
| 2 | `--agents` CLI 플래그 | 현재 세션만 |
| 3 | `.claude/agents/` | 현재 프로젝트 |
| 4 | `~/.claude/agents/` | 내 모든 프로젝트 |
| 5(최저) | 플러그인 `agents/` 디렉터리 | 플러그인이 활성화된 곳 |
- **충돌 규칙**: 이름이 겹칠 때만 의미가 있다. 이름이 다르면 모두 사용 가능.
- **CLI 정의**: 빠른 테스트·스크립트용으로 JSON을 `claude --agents '{...}'`로 넘기며 **그 세션에만** 존재한다.
- **내장 서브에이전트**: Explore(편집 도구 없이 빠른 코드 탐색), Plan(계획 모드 설계), General-purpose(탐색+실행 다단계 작업). `permissions`의 deny 규칙(`"Agent(Explore)"`)으로 특정 서브에이전트를 비활성화할 수 있다.
- **실무 활용(해석)**: 팀 공용은 프로젝트 `.claude/agents/`에 커밋해 공유, 개인 취향은 `~/.claude/agents/`, 조직 정책으로 강제할 것은 관리형 설정, 시험은 CLI 플래그가 편하다.
- **함정**: 같은 이름을 상위가 가리고 있으면 내가 고친 파일이 "안 먹는" 것처럼 보인다. 이름 충돌부터 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
    A["1 관리형 설정 (조직)"] --> B["2 --agents 플래그 (세션)"]
    B --> C["3 .claude/agents (프로젝트)"]
    C --> D["4 ~/.claude/agents (개인)"]
    D --> E["5 플러그인 agents"]
    A -.->|"이름 충돌 시 위가 승리"| E
```
```mermaid
flowchart LR
    R["code-reviewer 호출"] --> Q{"같은 이름이 여러 곳?"}
    Q -->|"예"| W["가장 높은 우선순위 사용"]
    Q -->|"아니오"| U["그대로 사용"]
```

## 예시
- 프로젝트 `.claude/agents/code-reviewer.md`와 개인 `~/.claude/agents/code-reviewer.md`가 같은 이름이면 프로젝트 쪽이 사용된다.
- 보안팀이 관리형 설정으로 `security-reviewer`를 배포하면 개발자가 같은 이름으로 덮어쓸 수 없다.
- 교육 포인트: "설정이 여러 층일 때 어느 것이 이기나"는 AI 도구 도입 때 자주 묻는 질문(조직 정책 vs 개인 설정).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정의 위치 우선순위 | 같은 이름 충돌 시 승자 결정 |
| [서브에이전트 정의 파일](#subagent-definition-file) | 파일 형식 자체 |
| [description](#subagent-description-writing) | 위임 시점 안내문 |
| 권한 규칙 | 도구 실행 허용·거부는 별도 설정 |

## 더 읽을거리
- [Custom subagents (Claude Code 문서)](https://code.claude.com/docs/en/sub-agents) — Scope priority 표, CLI 정의, 내장 서브에이전트를 확인.
